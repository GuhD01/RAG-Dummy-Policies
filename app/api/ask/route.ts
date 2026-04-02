import OpenAI from "openai";
import { formatContext, retrieveTopK } from "@/lib/rag";
import { buildGroundedPrompt } from "@/lib/prompt";
import { getMDContext, formatMDContext } from "@/lib/md";

const client = new OpenAI({
  apiKey: process.env.OPENAI_API_KEY,
});

export async function POST(req: Request) {
  try {
    const body = await req.json();
    const question = String(body?.question || "").trim();
    const mode = String(body?.mode || "rag").toLowerCase();

    if (!question) {
      return Response.json(
        { error: "Question is required." },
        { status: 400 }
      );
    }

    let context = "";
    let returnedContext: Array<{
      score?: number;
      source?: string;
      sheet?: string;
      row_number?: number;
      text: string;
    }> = [];

    if (mode === "rag") {
      const embeddingResponse = await client.embeddings.create({
        model: "text-embedding-3-small",
        input: question,
      });

      const queryEmbedding = embeddingResponse.data[0].embedding;
      const retrieved = retrieveTopK(queryEmbedding, 5);
      context = formatContext(retrieved);

      returnedContext = retrieved.map((r) => ({
        score: r.score,
        sheet: r.chunk.sheet,
        row_number: r.chunk.row_number,
        text: r.chunk.text,
      }));
    } else if (mode === "md") {
      const mdItems = getMDContext(question);
      context = formatMDContext(mdItems);

      returnedContext = mdItems.map((item) => ({
        source: item.source,
        text: item.text,
      }));
    } else {
      return Response.json(
        { error: "Invalid mode." },
        { status: 400 }
      );
    }

    const prompt = buildGroundedPrompt(question, context);

    const response = await client.responses.create({
      model: "gpt-5-nano",
      input: prompt,
    });

    return Response.json({
      answer: response.output_text,
      retrieved: returnedContext,
      mode,
    });
  } catch (error) {
    console.error(error);
    return Response.json(
      { error: "Something went wrong while answering the question." },
      { status: 500 }
    );
  }
}