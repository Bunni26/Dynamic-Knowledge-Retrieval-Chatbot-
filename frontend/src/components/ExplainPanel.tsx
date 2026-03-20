import React from 'react';
import type { Explanation } from '../types';
import { ConfidenceBadge } from './ConfidenceBadge';

interface ExplainPanelProps {
  explanation: Explanation | null;
}

export const ExplainPanel: React.FC<ExplainPanelProps> = ({ explanation }) => {
  if (!explanation) {
    return null;
  }

  return (
    <div className="explain-panel">
      <h3>Explanation</h3>
      
      <div className="concepts-section">
        <h4>Key Concepts</h4>
        {explanation.concepts.map((concept, index) => (
          <div key={index} className="concept-item">
            <span className="concept-name">{concept.concept}</span>
            <ConfidenceBadge score={concept.score} />
          </div>
        ))}
      </div>

      <div className="highlights-section">
        <h4>Key Sentences</h4>
        {explanation.highlighted_sentences.map((sentence, index) => (
          <div key={index} className="highlighted-sentence">
            {sentence}
          </div>
        ))}
      </div>
    </div>
  );
};
