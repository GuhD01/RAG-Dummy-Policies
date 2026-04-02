import fs from "fs";
import path from "path";

export type MDContextItem = {
  source: string;
  text: string;
};

function readMarkdownFile(filename: string): MDContextItem {
  const filePath = path.join(process.cwd(), "md", filename);
  const text = fs.readFileSync(filePath, "utf-8");

  return {
    source: filename,
    text,
  };
}

export function getMDContext(question: string): MDContextItem[] {
  const q = question.toLowerCase();
  const results: MDContextItem[] = [];

  const add = (filename: string) => {
    if (!results.some((r) => r.source === filename)) {
      results.push(readMarkdownFile(filename));
    }
  };

  if (
    q.includes("ai") ||
    q.includes("research") ||
    q.includes("disclos") ||
    q.includes("application")
  ) {
    add("ai_governance.md");
    add("procedures.md");
  }

  if (
    q.includes("risk") ||
    q.includes("compliance") ||
    q.includes("confidential") ||
    q.includes("privacy") ||
    q.includes("sensitive")
  ) {
    add("ai_risk.md");
  }

  if (
    q.includes("security") ||
    q.includes("incident") ||
    q.includes("cyber") ||
    q.includes("control")
  ) {
    add("cyber_security.md");
  }

  if (results.length === 0) {
    add("ai_governance.md");
    add("ai_risk.md");
    add("cyber_security.md");
    add("procedures.md");
  }

  return results;
}

export function formatMDContext(items: MDContextItem[]): string {
  return items
    .map(
      (item, index) =>
        `[Context ${index + 1}]
Source: ${item.source}
Content:
${item.text}`
    )
    .join("\n\n");
}