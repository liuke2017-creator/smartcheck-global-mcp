# SmartCheck Global MCP Server (`smartcheck-global-mcp`)

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-liuke2017-creator-smartcheck-global-mcp-91de6c66/badge.svg)](https://www.tensorblock.co/mcp/servers/github-liuke2017-creator-smartcheck-global-mcp-91de6c66)

Zero-dependency, 100% local Python MCP server (JSON-RPC 2.0 over `stdio`) providing **7 deterministic financial, cross-border trade risk, and AI-search utilities** for Claude Desktop, Cursor, Windsurf, and MCP-compatible agents worldwide.

No API keys. No third-party packages. No cloud uploads. Pure Python 3.10+ standard library.

## Available Tools (7 Deterministic Utilities)

1. **`calc_true_loan_apr`** — Solves exact annualized APR and effective compound EAR on flat-rate auto financing, consumer installment quotes, and upfront origination fees.
2. **`compare_mortgage_prepayment`** — Runs exact monthly amortization comparing lump-sum extra mortgage payments under **shorten-term** vs. **recast lower monthly payment**.
3. **`audit_geo_ai_visibility`** — Scores articles and landing pages for ChatGPT Search, Perplexity, Google AI Overviews, and DeepSeek citation readiness (structured headings, numeric anchors, entity density).
4. **`screen_china_supplier_risk`** — Pre-wire risk radar for global importers sourcing from Mainland China under China's 2024 New Company Law (18-digit USCC check, zero paid-in capital risk, offshore/personal bank red flags, circular red seal verification, One-Person LLC statutory leverage).
5. **`audit_export_lc_soft_clauses`** — Scans SWIFT MT700 export Letter of Credit terms for high-risk UCP 600 soft clauses (applicant-signed inspection certificates, non-operative clauses, direct B/L release traps).
6. **`calc_ecommerce_breakeven_roi`** — Calculates true e-commerce breakeven ROAS/ROI factoring in high return rates, platform commissions, and unrecoverable outbound shipping.
7. **`calc_insurance_savings_irr`** — Solves exact annual IRR of recurring-premium whole-life or annuity savings policies directly from guaranteed cash value schedules.

## Quick Start

### Option 1: Direct Python (Zero Dependencies, Python 3.10+)

Clone this repository and add it to Claude Desktop (`claude_desktop_config.json`) or Cursor (`.cursor/mcp.json`):

```json
{
  "mcpServers": {
    "smartcheck-global": {
      "command": "python",
      "args": ["/path/to/smartcheck-global-mcp/smartcheck_mcp_server.py"]
    }
  }
}
```

### Option 2: Run with `uvx` (No Manual Clone)

```json
{
  "mcpServers": {
    "smartcheck-global": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/liuke2017-creator/smartcheck-global-mcp",
        "smartcheck-global-mcp"
      ]
    }
  }
}
```

### Option 3: Docker

```bash
docker build -t smartcheck-global-mcp .
docker run -i --rm smartcheck-global-mcp
```

## Free Browser Extensions & Web Utilities (100% Local, Zero Tracking)

- **Free Web Calculators & Guides**: https://smartchecktools.pages.dev/
- **TrueAPR (Microsoft Edge Add-on — Free)**: https://microsoftedge.microsoft.com/addons/detail/fifenokhoiaelelcamiengaocncdobkc
- **GEO Sight (Microsoft Edge Add-on — Free)**: https://microsoftedge.microsoft.com/addons/detail/kjoecbbdiepjijiflconhglojjcbjlep
- **SubRadar (Microsoft Edge Add-on — Free)**: https://microsoftedge.microsoft.com/addons/detail/obondcafcleanjidmpmafhhobhbdhglj

## Pro Offline Kits (Instant Download, Zero Cloud Uploads)

- **China Supplier Due-Diligence & Bilingual PO Defense Kit ($49)**: Full 2026 Playbook (`.docx`) with 10 copy-paste side-by-side EN/ZH China-enforceable clauses + standalone offline Risk Radar & Bilingual PO Addendum generator — https://liuke6.gumroad.com/l/china-supplier-defense-kit
- **SaaS & Shopify GDPR Privacy & Chargeback Shield ($29)**: https://liuke6.gumroad.com/l/saas-shopify-gdpr-shield
- **AI Search Visibility & GEO Auditor Pro ($19)**: https://liuke6.gumroad.com/l/geo-ai-visibility-auditor
- **Global Invoice & W-8BEN Tax Shield ($19)**: https://liuke6.gumroad.com/l/invoice-w8ben-tax-shield
- **2026 LLM API Token Cost & 80/20 Hybrid Router ($19)**: https://liuke6.gumroad.com/l/llm-api-cost-router
- **Global True APR & Mortgage Trap Detector ($9)**: https://liuke6.gumroad.com/l/true-apr-mortgage-detector

## License & Disclaimer

MIT License. Educational and operational calculation/checklist utilities only; not formal legal or financial advice.
