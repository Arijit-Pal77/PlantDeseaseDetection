import React from 'react';

type Prediction = {
  label: string;
  confidence: number;
};

interface ResultCardProps {
  predictions: Prediction[];
}

export const ResultCard: React.FC<ResultCardProps> = ({ predictions }) => {
  if (!predictions || predictions.length === 0) return null;

  return (
    <div className="result-card">
      <h2>Prediction Results</h2>
      <div className="predictions-list">
        {predictions.map((pred, index) => {
          const confidencePercent = (pred.confidence * 100).toFixed(1);
          const isTopResult = index === 0;
          
          return (
            <div key={index} className={`prediction-item ${isTopResult ? 'top-result' : ''}`}>
              <div className="prediction-header">
                <span className="prediction-label">{pred.label}</span>
                <span className="prediction-percent">{confidencePercent}%</span>
              </div>
              <div className="progress-bar-bg">
                <div 
                  className={`progress-bar-fill ${isTopResult ? 'primary-fill' : 'secondary-fill'}`}
                  style={{ width: `${confidencePercent}%` }}
                />
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
};
