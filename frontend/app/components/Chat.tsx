/**
 * Chat component for interacting with RAG QA Chatbot.
 */
'use client';

import React, { useState } from 'react';
import { ask } from '../services/api';

export default function Chat() {
  const [question, setQuestion] = useState('');
  const [loading, setLoading] = useState(false);
  const [answer, setAnswer] = useState<string | null>(null);
  const [sources, setSources] = useState<string[]>([]);
  const [error, setError] = useState<string | null>(null);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!question.trim()) return;

    setLoading(true);
    setError(null);
    setAnswer(null);
    setSources([]);

    try {
      const response = await ask(question);
      setAnswer(response.answer);
      setSources(response.sources || []);
    } catch (err) {
      setError('Failed to get answer. Please try again.');
      console.error('Error:', err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-2xl mx-auto">
      <form onSubmit={handleSubmit} className="space-y-4">
        <textarea
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          placeholder="Ask a question..."
          className="w-full p-3 border rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
          rows={4}
          disabled={loading}
        />
        <button
          type="submit"
          disabled={loading}
          className="w-full bg-blue-500 text-white p-3 rounded-lg font-semibold hover:bg-blue-600 disabled:bg-gray-400"
        >
          {loading ? 'Loading...' : 'Ask'}
        </button>
      </form>

      {error && <div className="mt-4 p-4 bg-red-100 text-red-700 rounded-lg">{error}</div>}
      
      {answer && (
        <div className="mt-4 p-4 bg-green-100 text-green-800 rounded-lg">
          <p className="whitespace-pre-wrap">{answer}</p>
          
          {sources.length > 0 && (
            <div className="mt-4 pt-4 border-t border-green-200">
              <p className="font-semibold text-sm mb-2">Sources:</p>
              <ul className="list-disc list-inside text-sm">
                {sources.map((source, index) => (
                  <li key={index}>{source}</li>
                ))}
              </ul>
            </div>
          )}
        </div>
      )}
    </div>
  );
}
