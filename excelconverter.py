from pathlib import Path
import pandas as pd


EXCEL_PATH = "IBM Open Pages.xlsx"
OUTPUT_DIR = Path("md")


def clean(value) -> str:
    if pd.isna(value):
        return ""
    text = str(value).replace("\xa0", " ").strip()
    return " ".join(text.split())


def read_sheet(xls: pd.ExcelFile, sheet_name: str) -> pd.DataFrame:
    df = pd.read_excel(xls, sheet_name=sheet_name)
    df.columns = [clean(c) for c in df.columns]
    return df.fillna("")


def write_md(filename: str, content: str) -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUTPUT_DIR / filename
    path.write_text(content.strip() + "\n", encoding="utf-8")
    print(f"Created: {path}")


def build_ai_governance_md(df: pd.DataFrame) -> str:
    lines = ["# AI Governance in University Research", ""]

    first_row = df.iloc[0].to_dict() if not df.empty else {}

    purpose = clean(first_row.get("Purpose", ""))
    scope = clean(first_row.get("Scope", ""))

    if purpose:
        lines += ["## Purpose", purpose, ""]
    if scope:
        lines += ["## Scope", scope, ""]

    lines += ["## Governance Statements", ""]
    for _, row in df.iterrows():
        statement = clean(row.get("Statements", ""))
        details = clean(row.get("Statement Details", ""))
        role = clean(row.get("Roles", ""))
        role_def = clean(row.get("Role Definitions", ""))
        definitions = clean(row.get("Definitions", ""))

        if statement:
            lines += [f"### {statement}", ""]
        if details:
            lines += [details, ""]
        if role:
            lines += [f"**Role:** {role}", ""]
        if role_def:
            lines += [f"**Role Responsibilities:**", role_def, ""]
        if definitions:
            lines += [f"**Definitions:**", definitions, ""]

    return "\n".join(lines)


def build_ai_risk_md(df: pd.DataFrame) -> str:
    lines = ["# AI Risk", "", "## Risk Register", ""]
    for _, row in df.iterrows():
        risk = clean(row.get("Risk", ""))
        desc = clean(row.get("Description", ""))
        domain = clean(row.get("Domain", ""))
        assess = clean(row.get("Assessment Method", ""))
        basel = clean(row.get("Basel Risk Category", ""))

        if not risk:
            continue

        lines += [f"### {risk}", ""]
        if desc:
            lines += [desc, ""]
        if domain:
            lines += [f"- **Domain:** {domain}"]
        if assess:
            lines += [f"- **Assessment Method:** {assess}"]
        if basel:
            lines += [f"- **Basel Risk Category:** {basel}"]
        if domain or assess or basel:
            lines += [""]

    return "\n".join(lines)


def build_cyber_security_md(policy_df: pd.DataFrame, risk_df: pd.DataFrame) -> str:
    lines = ["# Cyber and Information Security", ""]

    first_row = policy_df.iloc[0].to_dict() if not policy_df.empty else {}
    purpose = clean(first_row.get("Purpose", ""))
    scope = clean(first_row.get("Scope", ""))
    references = clean(first_row.get("References", ""))

    if purpose:
        lines += ["## Purpose", purpose, ""]
    if scope:
        lines += ["## Scope", scope, ""]

    lines += ["## Security Policy Statements", ""]
    for _, row in policy_df.iterrows():
        statement = clean(row.get("Statements", ""))
        details = clean(row.get("Statement Details", ""))
        role = clean(row.get("Roles", ""))
        role_def = clean(row.get("Role Definitions", ""))
        definitions = clean(row.get("Definitions", ""))
        refs = clean(row.get("References", ""))

        if statement:
            lines += [f"### {statement}", ""]
        if details:
            lines += [details, ""]
        if role:
            lines += [f"**Role:** {role}", ""]
        if role_def:
            lines += [f"**Role Responsibilities:**", role_def, ""]
        if definitions:
            lines += [f"**Definitions:**", definitions, ""]
        if refs:
            lines += [f"**References:**", refs, ""]

    lines += ["## Cyber Security Risks", ""]
    for _, row in risk_df.iterrows():
        risk = clean(row.get("Risk", ""))
        desc = clean(row.get("Description", ""))
        if not risk:
            continue
        lines += [f"### {risk}", "", desc, ""]

    if references:
        lines += ["## Reference Frameworks", references, ""]

    return "\n".join(lines)


def build_procedures_md(ai_proc_df: pd.DataFrame, cyber_proc_df: pd.DataFrame) -> str:
    lines = ["# Procedures", ""]

    lines += ["## AI Procedures", ""]
    for _, row in ai_proc_df.iterrows():
        name = clean(row.get("Name", ""))
        desc = clean(row.get("Description", ""))
        proc = clean(row.get("Procedure Text", ""))
        control = clean(row.get("Control", ""))
        risk = clean(row.get("Risk", ""))
        risk_desc = clean(row.get("Risk Description", ""))
        extra = clean(row.get("Unnamed: 6", ""))

        heading = name if name else risk if risk else "AI Procedure Record"
        lines += [f"### {heading}", ""]
        if desc:
            lines += [f"**Description:**", desc, ""]
        if proc:
            lines += [f"**Procedure Text:**", proc, ""]
        if control:
            lines += [f"**Control:**", control, ""]
        if risk:
            lines += [f"**Risk:** {risk}", ""]
        if risk_desc:
            lines += [f"**Risk Description:**", risk_desc, ""]
        if extra:
            lines += [f"**Additional Note:**", extra, ""]

    lines += ["## Cybersecurity Procedures", ""]
    for _, row in cyber_proc_df.iterrows():
        name = clean(row.get("Name", ""))
        desc = clean(row.get("Description", ""))
        proc = clean(row.get("Procedure Text", ""))
        control = clean(row.get("Control", ""))
        risk = clean(row.get("Risk", ""))
        risk_desc = clean(row.get("Risk Description", ""))

        heading = name if name else risk if risk else "Cyber Procedure Record"
        lines += [f"### {heading}", ""]
        if desc:
            lines += [f"**Description:**", desc, ""]
        if proc:
            lines += [f"**Procedure Text:**", proc, ""]
        if control:
            lines += [f"**Control:**", control, ""]
        if risk:
            lines += [f"**Risk:** {risk}", ""]
        if risk_desc:
            lines += [f"**Risk Description:**", risk_desc, ""]

    return "\n".join(lines)


def build_use_case_md(df: pd.DataFrame, title: str) -> str:
    lines = [f"# {title}", ""]
    for _, row in df.iterrows():
        name = clean(row.get("Name", ""))
        purpose = clean(row.get("Purpose", ""))
        desc = clean(row.get("Description", ""))
        use_type = clean(row.get("Use Type", ""))

        heading = name if name else "Use Case"
        lines += [f"## {heading}", ""]
        if use_type:
            lines += [f"- **Use Type:** {use_type}", ""]
        if purpose:
            lines += [f"**Purpose:**", purpose, ""]
        if desc:
            lines += [f"**Description:**", desc, ""]

    return "\n".join(lines)


def main() -> None:
    xls = pd.ExcelFile(EXCEL_PATH)

    ai_gov = read_sheet(xls, "AI Governance in University Res")
    ai_proc = read_sheet(xls, "Sheet9")
    ai_use = read_sheet(xls, "AI Use Case")
    ai_risk = read_sheet(xls, "AI Risk")
    cyber_policy = read_sheet(xls, "Cyber & Information Security in")
    cyber_proc = read_sheet(xls, "Sheet10")
    cyber_use = read_sheet(xls, "Cyber Security Use Case")
    cyber_risk = read_sheet(xls, "Cyber Security Risk")

    write_md("ai_governance.md", build_ai_governance_md(ai_gov))
    write_md("ai_risk.md", build_ai_risk_md(ai_risk))
    write_md("cyber_security.md", build_cyber_security_md(cyber_policy, cyber_risk))
    write_md("procedures.md", build_procedures_md(ai_proc, cyber_proc))
    write_md("ai_use_case.md", build_use_case_md(ai_use, "AI Use Case"))
    write_md("cyber_security_use_case.md", build_use_case_md(cyber_use, "Cyber Security Use Case"))


if __name__ == "__main__":
    main()