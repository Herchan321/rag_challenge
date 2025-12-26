/**
 * Home page for RAG QA Chatbot.
 */
'use client';

import React from 'react';
import Chat from './components/Chat';

export default function Page() {
  return (
    <main className="min-h-screen bg-gray-50">
      <div className="container mx-auto py-8">
        <h1 className="text-4xl font-bold mb-8">RAG QA Chatbot</h1>
        <Chat />
      </div>
    </main>
  );
}
