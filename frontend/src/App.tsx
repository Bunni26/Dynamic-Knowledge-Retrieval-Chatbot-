import React, { useState } from 'react';
import { ChatWindow } from './components/ChatWindow';
import { MessageBubble } from './components/MessageBubble';
import { SourcePanel } from './components/SourcePanel';
import { ExplainPanel } from './components/ExplainPanel';
import { UploadModal } from './components/UploadModal';
import { useQuery } from './hooks/useQuery';
import type { QueryResponse } from './types';

interface Message {
  id: string;
  type: 'user' | 'assistant';
  content: string;
  timestamp: Date;
  response?: QueryResponse;
}

function App() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [inputValue, setInputValue] = useState('');
  const [selectedSourceIndex, setSelectedSourceIndex] = useState<number | null>(null);
  const [isUploadModalOpen, setIsUploadModalOpen] = useState(false);
  const [currentResponse, setCurrentResponse] = useState<QueryResponse | null>(null);
  
  const { loading, error, executeQuery } = useQuery();

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!inputValue.trim() || loading) return;

    const userMessage: Message = {
      id: Date.now().toString(),
      type: 'user',
      content: inputValue,
      timestamp: new Date(),
    };

    setMessages((prev) => [...prev, userMessage]);
    setInputValue('');

    try {
      const response = await executeQuery(inputValue);
      setCurrentResponse(response);

      const assistantMessage: Message = {
        id: (Date.now() + 1).toString(),
        type: 'assistant',
        content: response.answer,
        timestamp: new Date(),
        response,
      };

      setMessages((prev) => [...prev, assistantMessage]);
    } catch (err) {
      console.error('Query failed:', err);
    }
  };

  return (
    <div className="app">
      <header className="app-header">
        <h1>Explainable RAG</h1>
        <button onClick={() => setIsUploadModalOpen(true)}>Upload Document</button>
      </header>

      <div className="app-content">
        <div className="main-panel">
          <div className="messages-container">
            {messages.map((message) => (
              <div key={message.id} className={`message ${message.type}`}>
                {message.type === 'user' ? (
                  <div className="user-message">{message.content}</div>
                ) : (
                  message.response && (
                    <MessageBubble
                      answer={message.response.answer}
                      sources={message.response.sources}
                      onSourceClick={setSelectedSourceIndex}
                    />
                  )
                )}
              </div>
            ))}
            {loading && <div className="loading">Thinking...</div>}
            {error && <div className="error">{error}</div>}
          </div>

          <form onSubmit={handleSubmit} className="input-form">
            <input
              type="text"
              value={inputValue}
              onChange={(e) => setInputValue(e.target.value)}
              placeholder="Ask a question..."
              disabled={loading}
            />
            <button type="submit" disabled={loading || !inputValue.trim()}>
              Send
            </button>
          </form>
        </div>

        <div className="sidebar">
          {currentResponse && (
            <>
              <SourcePanel
                sources={currentResponse.sources}
                selectedIndex={selectedSourceIndex}
              />
              <ExplainPanel explanation={currentResponse.explanation || null} />
            </>
          )}
        </div>
      </div>

      <UploadModal
        isOpen={isUploadModalOpen}
        onClose={() => setIsUploadModalOpen(false)}
        onSuccess={() => {
          console.log('Upload successful');
        }}
      />
    </div>
  );
}

export default App;
