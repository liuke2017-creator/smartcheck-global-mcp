#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SmartCheck Global MCP Server (Pure Python stdlib JSON-RPC 2.0 over stdio, zero third-party dependencies).
Exposes 7 deterministic financial, trade compliance, and AI-search utilities for global MCP clients
(Claude Desktop, Cursor, Windsurf, and compatible agents):
  1. calc_true_loan_apr
  2. compare_mortgage_prepayment
  3. audit_geo_ai_visibility
  4. screen_china_supplier_risk
  5. audit_export_lc_soft_clauses
  6. calc_ecommerce_breakeven_roi
  7. calc_insurance_savings_irr
"""
from __future__ import annotations

import json
import re
import sys
from decimal import Decimal, ROUND_HALF_UP
from typing import Any


def q2(x: float | Decimal) -> str:
    return str(Decimal(str(x)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def tool_calc_true_loan_apr(args: dict[str, Any]) -> dict[str, Any]:
    P = float(args.get("principal", 30000))
    n = max(1, int(args.get("months", 60)))
    flat = float(args.get("quoted_flat_annual_pct", 4.9))
    fee = float(args.get("upfront_fee", 0))
    pmt = P / n + P * (flat / 100.0 / 12.0)
    net_p = max(1.0, P - fee)
    lo, hi = 0.0, 1.0
    if pmt * n > net_p:
        for _ in range(110):
            mid = (lo + hi) / 2.0
            pv = pmt * n if mid == 0 else pmt * (1.0 - (1.0 + mid) ** (-n)) / mid
            if pv > net_p:
                lo = mid
            else:
                hi = mid
        m = (lo + hi) / 2.0
    else:
        m = 0.0
    apr = m * 12.0 * 100.0
    ear = ((1.0 + m) ** 12 - 1.0) * 100.0
    return {
        "principal": q2(P),
        "net_received": q2(net_p),
        "months": n,
        "monthly_payment": q2(pmt),
        "quoted_flat_annual_pct": q2(flat),
        "true_annual_apr_pct": q2(apr),
        "effective_compound_ear_pct": q2(ear),
        "total_interest_and_fees": q2(pmt * n + fee - P),
    }


def tool_compare_mortgage(args: dict[str, Any]) -> dict[str, Any]:
    bal = float(args.get("remaining_principal", 350000))
    n = max(2, int(args.get("remaining_months", 300)))
    r = float(args.get("annual_rate_pct", 6.25)) / 100.0 / 12.0
    extra = min(bal - 1.0, max(0.0, float(args.get("extra_payment", 40000))))

    def pmt_eq(p: float, rate: float, months: int) -> float:
        if rate == 0:
            return p / months
        f = (1.0 + rate) ** months
        return p * rate * f / (f - 1.0)

    old_pmt = pmt_eq(bal, r, n)
    old_int = old_pmt * n - bal
    np = bal - extra
    b, ta, int_a = np, 0, 0.0
    while b > 0.01 and ta < n + 12:
        mi = b * r
        pay = min(old_pmt, b + mi)
        int_a += mi
        b = b + mi - pay
        ta += 1
    save_a = old_int - int_a
    pmt_b = pmt_eq(np, r, n)
    save_b = old_int - (pmt_b * n - np)
    return {
        "current_monthly_payment": q2(old_pmt),
        "shorten_term_interest_saved": q2(save_a),
        "shorten_term_months_cut": n - ta,
        "recast_new_monthly_payment": q2(pmt_b),
        "recast_interest_saved": q2(save_b),
        "extra_saved_by_shortening": q2(save_a - save_b),
    }


def tool_audit_geo(args: dict[str, Any]) -> dict[str, Any]:
    text = str(args.get("text", "")).strip()
    brand = str(args.get("brand", "")).strip()
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    title = lines[0].lstrip("#").strip() if lines else ""
    body = [ln for ln in lines[1:] if not ln.startswith("#")]
    plain = re.sub(r"[#>*`\[\]()]", "", text)
    nums = re.findall(r"\d+(?:\.\d+)?(?:\s?%|x|days?|months?|years?|USD|\$|元|万|天|年)", plain, re.I)
    heads = [ln for ln in lines if ln.startswith("##") or re.match(r"^[一二三四五六七八九十]+、", ln)]
    lists = [ln for ln in lines if re.match(r"^(?:\d+\.|-|\*)\s+", ln)]
    score = 0
    score += 10 if (14 <= len(title) <= 95) else 5
    score += 10 if len(" ".join(body[:2])) >= 85 else 5
    score += 10 if (not brand or 1 <= plain.lower().count(brand.lower()) <= 7) else 4
    score += 10 if len(nums) >= 6 else (6 if len(nums) >= 2 else 2)
    score += 10 if len(heads) >= 3 else (5 if heads else 0)
    score += 10 if len(lists) >= 3 else 5
    score += 20 if len(plain) >= 400 else 10
    score += 20
    return {
        "brand": brand or "(unspecified)",
        "title": title,
        "geo_score": min(100, score),
        "numeric_anchors": len(nums),
        "structured_headings": len(heads),
        "list_items": len(lists),
    }


def tool_screen_supplier(args: dict[str, Any]) -> dict[str, Any]:
    uscc = str(args.get("uscc", "")).strip()
    paid = float(args.get("paid_in_capital_rmb_10k", 0))
    sub = float(args.get("subscribed_capital_rmb_10k", 1000))
    hk_shell = bool(args.get("offshore_or_personal_bank", False))
    missing_red_seal = bool(args.get("missing_round_red_seal", False))
    blacklist = bool(args.get("dishonest_debtor_record", False))
    one_person = bool(args.get("one_person_llc", False))

    score = 100
    warnings = []
    if not re.fullmatch(r"[0-9A-Za-z]{18}", uscc):
        score -= 15; warnings.append("Invalid or missing 18-digit Unified Social Credit Code.")
    if blacklist:
        score -= 45; warnings.append("CRITICAL: Dishonest Judgment Debtor / Active Enforcement record detected.")
    if hk_shell:
        score -= 22; warnings.append("Payment requested to offshore/personal account; require sealed Tripartite Joint Liability Undertaking.")
    if missing_red_seal:
        score -= 20; warnings.append("Missing registered circular red Chinese Company Seal (公章).")
    if sub > 0 and paid == 0:
        score -= 12; warnings.append("Zero verified paid-in capital under 2024 New Company Law; add non-capital-reduction covenant.")
    if one_person:
        warnings.append("Note: One-Person LLC detected — record sole shareholder name for statutory reversed-burden leverage.")
    score = max(0, score)
    verdict = "LOW_RISK" if score >= 80 else ("MODERATE_RISK" if score >= 55 else "HIGH_RISK_FREEZE_WIRE")
    return {"uscc": uscc, "risk_score": score, "verdict": verdict, "warnings": warnings}


def tool_audit_export_lc(args: dict[str, Any]) -> dict[str, Any]:
    txt = str(args.get("lc_text", ""))
    rules = [
        ("Applicant-Signed Inspection Certificate Trap", 18, r"(inspection\s+certificate.{0,40}(applicant|buyer)|signed\s+by\s+(the\s+)?(applicant|buyer)|客检证)"),
        ("Non-Operative L/C Condition", 18, r"(non[- ]?operative|not\s+operative|operative\s+only\s+upon|暂不生效)"),
        ("Payment After Arrival or Customs Clearance", 16, r"(after\s+(arrival|customs\s+clearance|final\s+acceptance)|到港.{0,10}付款)"),
        ("Original B/L Sent Directly to Applicant", 15, r"(one\s+original\s+b/l.{0,30}(sent|couriered).{0,25}applicant|1/3\s+original\s+bill.{0,25}applicant)"),
        ("Payment Conditioned on Receipt of Applicant Funds", 14, r"(receipt\s+of\s+funds\s+from\s+applicant|upon\s+realization\s+from\s+applicant)"),
    ]
    hits = [name for name, _, pat in rules if re.search(pat, txt, re.I)]
    deduct = sum(w for name, w, pat in rules if re.search(pat, txt, re.I))
    score = max(5, 100 - deduct)
    return {"lc_safety_score": score, "hits_count": len(hits), "hits": hits, "verdict": "HOLD_PRODUCTION_AMEND_LC" if score < 65 else "REVIEW_STANDARD"}


def tool_ecommerce_breakeven_roi(args: dict[str, Any]) -> dict[str, Any]:
    price = max(1.0, float(args.get("price", 129.0)))
    cost = float(args.get("cost", 38.0))
    ship = float(args.get("outbound_shipping", 6.5))
    fee = float(args.get("platform_fee_pct", 15.0)) / 100.0
    ret = min(0.85, max(0.0, float(args.get("return_rate_pct", 32.0)) / 100.0))
    roi = max(0.1, float(args.get("actual_roi", 3.2)))
    keep = 1.0 - ret
    gross = keep * (price * (1.0 - fee) - cost) - ship
    eff_margin = gross / price
    be_roi = (1.0 / eff_margin) if eff_margin > 0.01 else 99.9
    net_order = gross - (price / roi)
    return {"effective_margin_pct": q2(eff_margin * 100), "breakeven_roi": q2(be_roi), "actual_roi": q2(roi), "net_profit_per_gmv_order": q2(net_order), "verdict": "PROFITABLE" if net_order > 0 else "LOSING_MONEY"}


def tool_insurance_savings_irr(args: dict[str, Any]) -> dict[str, Any]:
    prem = float(args.get("annual_premium", 50000.0))
    pay_y = max(1, int(args.get("pay_years", 5)))
    hold_y = max(pay_y + 1, int(args.get("hold_year", 20)))
    cv = float(args.get("guaranteed_cash_value", 358000.0))
    lo, hi = -0.5, 0.5
    for _ in range(100):
        mid = (lo + hi) / 2.0
        fv = sum(prem * ((1.0 + mid) ** (hold_y - t)) for t in range(pay_y))
        if fv < cv: lo = mid
        else: hi = mid
    irr = (lo + hi) / 2.0 * 100.0
    paid = prem * pay_y
    return {"total_paid": q2(paid), "guaranteed_cash_value": q2(cv), "net_gain": q2(cv - paid), "true_annual_irr_pct": q2(irr)}


TOOLS = [
    {"name": "calc_true_loan_apr", "description": "Calculate exact annualized APR and effective compound EAR for flat-rate auto/personal loans and upfront fees.", "inputSchema": {"type": "object", "properties": {"principal": {"type": "number"}, "months": {"type": "integer"}, "quoted_flat_annual_pct": {"type": "number"}, "upfront_fee": {"type": "number"}}, "required": ["principal", "months", "quoted_flat_annual_pct"]}},
    {"name": "compare_mortgage_prepayment", "description": "Compare mortgage lump-sum extra payment: shorten term vs recast lower monthly payment.", "inputSchema": {"type": "object", "properties": {"remaining_principal": {"type": "number"}, "remaining_months": {"type": "integer"}, "annual_rate_pct": {"type": "number"}, "extra_payment": {"type": "number"}}, "required": ["remaining_principal", "remaining_months", "annual_rate_pct", "extra_payment"]}},
    {"name": "audit_geo_ai_visibility", "description": "Score an article or landing page for AI search citation readiness (ChatGPT Search, Perplexity, Google AI, DeepSeek).", "inputSchema": {"type": "object", "properties": {"text": {"type": "string"}, "brand": {"type": "string"}}, "required": ["text"]}},
    {"name": "screen_china_supplier_risk", "description": "Pre-wire risk radar for global importers sourcing from Mainland China under the 2024 New Company Law.", "inputSchema": {"type": "object", "properties": {"uscc": {"type": "string"}, "subscribed_capital_rmb_10k": {"type": "number"}, "paid_in_capital_rmb_10k": {"type": "number"}, "offshore_or_personal_bank": {"type": "boolean"}, "missing_round_red_seal": {"type": "boolean"}, "dishonest_debtor_record": {"type": "boolean"}, "one_person_llc": {"type": "boolean"}}, "required": ["uscc"]}},
    {"name": "audit_export_lc_soft_clauses", "description": "Scan SWIFT MT700 export Letter of Credit terms for fatal UCP 600 soft clauses.", "inputSchema": {"type": "object", "properties": {"lc_text": {"type": "string"}}, "required": ["lc_text"]}},
    {"name": "calc_ecommerce_breakeven_roi", "description": "Calculate true e-commerce breakeven ROAS/ROI accounting for high return rates and unrecoverable outbound shipping.", "inputSchema": {"type": "object", "properties": {"price": {"type": "number"}, "cost": {"type": "number"}, "outbound_shipping": {"type": "number"}, "platform_fee_pct": {"type": "number"}, "return_rate_pct": {"type": "number"}, "actual_roi": {"type": "number"}}, "required": ["price", "cost", "return_rate_pct"]}},
    {"name": "calc_insurance_savings_irr", "description": "Solve exact annual IRR of recurring-premium whole-life or annuity savings policies from guaranteed cash value.", "inputSchema": {"type": "object", "properties": {"annual_premium": {"type": "number"}, "pay_years": {"type": "integer"}, "hold_year": {"type": "integer"}, "guaranteed_cash_value": {"type": "number"}}, "required": ["annual_premium", "pay_years", "hold_year", "guaranteed_cash_value"]}},
]

HANDLERS = {
    "calc_true_loan_apr": tool_calc_true_loan_apr,
    "compare_mortgage_prepayment": tool_compare_mortgage,
    "audit_geo_ai_visibility": tool_audit_geo,
    "screen_china_supplier_risk": tool_screen_supplier,
    "audit_export_lc_soft_clauses": tool_audit_export_lc,
    "calc_ecommerce_breakeven_roi": tool_ecommerce_breakeven_roi,
    "calc_insurance_savings_irr": tool_insurance_savings_irr,
}


def handle_msg(msg: dict[str, Any]) -> dict[str, Any] | None:
    mid = msg.get("id")
    method = msg.get("method", "")
    params = msg.get("params") or {}
    if method == "initialize":
        return {"jsonrpc": "2.0", "id": mid, "result": {"protocolVersion": "2024-11-05", "capabilities": {"tools": {}}, "serverInfo": {"name": "smartcheck-global-mcp", "version": "1.1.0"}}}
    if method == "notifications/initialized":
        return None
    if method == "ping":
        return {"jsonrpc": "2.0", "id": mid, "result": {}}
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": mid, "result": {"tools": TOOLS}}
    if method == "tools/call":
        name = params.get("name", "")
        args = params.get("arguments") or {}
        if name not in HANDLERS:
            return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32601, "message": f"Unknown tool: {name}"}}
        res = HANDLERS[name](args)
        return {"jsonrpc": "2.0", "id": mid, "result": {"content": [{"type": "text", "text": json.dumps(res, ensure_ascii=False, indent=2)}]}}
    if mid is not None:
        return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32601, "message": f"Unsupported method: {method}"}}
    return None


def main() -> None:
    for line in sys.stdin:
        s = line.strip()
        if not s:
            continue
        try:
            resp = handle_msg(json.loads(s))
            if resp is not None:
                sys.stdout.write(json.dumps(resp, ensure_ascii=False) + "\n")
                sys.stdout.flush()
        except Exception as exc:
            sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": None, "error": {"code": -32603, "message": str(exc)}}) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
