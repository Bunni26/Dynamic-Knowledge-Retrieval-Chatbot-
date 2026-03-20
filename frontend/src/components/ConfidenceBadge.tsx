import React from 'react';

interface ConfidenceBadgeProps {
  score: number;
}

export const ConfidenceBadge: React.FC<ConfidenceBadgeProps> = ({ score }) => {
  const getColor = (score: number): string => {
    if (score >= 0.8) return 'green';
    if (score >= 0.6) return 'yellow';
    return 'red';
  };

  const percentage = Math.round(score * 100);
  const color = getColor(score);

  return (
    <span className={`confidence-badge ${color}`}>
      {percentage}%
    </span>
  );
};
