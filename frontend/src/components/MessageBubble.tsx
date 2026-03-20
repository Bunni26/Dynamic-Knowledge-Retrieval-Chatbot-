import React from 'react';
import type { Source } from '../types';

interface MessageBubbleProps {
  answer: string;
  sources: Source[];
  onSourceClick: (index: number) => void;
}

export const MessageBubble: React.FC<MessageBubbleProps> = ({
  answer,
  sources,
  onSourceClick,
}) => {
  return (
    <div className="message-bubble">
      <div className="answer">{answer}</div>
      {sources.length > 0 && (
        <div className="sources">
          {sources.map((source, index) => (
            <button
              key={source.chunk_id}
              className="source-link"
              onClick={() => onSourceClick(index)}
            >
              [Source {index + 1}]
            </button>
          ))}
        </div>
      )}
    </div>
  );
};
