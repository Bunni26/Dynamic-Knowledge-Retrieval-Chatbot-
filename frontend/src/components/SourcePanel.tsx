import React from 'react';
import type { Source } from '../types';
import { ConfidenceBadge } from './ConfidenceBadge';

interface SourcePanelProps {
  sources: Source[];
  selectedIndex: number | null;
}

export const SourcePanel: React.FC<SourcePanelProps> = ({ sources, selectedIndex }) => {
  return (
    <div className="source-panel">
      <h3>Retrieved Sources</h3>
      {sources.map((source, index) => (
        <div
          key={source.chunk_id}
          className={`source-item ${selectedIndex === index ? 'selected' : ''}`}
        >
          <div className="source-header">
            <span className="source-number">Source {index + 1}</span>
            <ConfidenceBadge score={source.score} />
          </div>
          <div className="source-text">{source.text}</div>
          {source.metadata && (
            <div className="source-metadata">
              {Object.entries(source.metadata).map(([key, value]) => (
                <span key={key} className="metadata-item">
                  {key}: {value}
                </span>
              ))}
            </div>
          )}
        </div>
      ))}
    </div>
  );
};
