/**
 * API service for RAG QA Chatbot backend.
 */

export interface AskResponse {
  answer: string;
  sources: string[];
  contexts: Array<{
    source: string | null;
    page: number | null;
    content: string;
  }>;
}

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

/**
 * Send a question to the RAG QA backend and get an answer.
 * @param question - The question to ask
 * @returns Promise with answer and retrieved contexts
 * @throws Error if the request fails
 */
export async function ask(question: string): Promise<AskResponse> {
  const response = await fetch(`${API_URL}/api/ask`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ question }),
  });

  if (!response.ok) {
    throw new Error(`API request failed: ${response.statusText}`);
  }

  return response.json();
}
