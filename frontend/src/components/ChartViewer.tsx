import React, { useEffect, useState } from 'react';
import './ChartViewer.css';

interface Props {
  charts: {
    [key: string]: string;
  };
}

export const ChartViewer: React.FC<Props> = ({ charts }) => {
  const chartKeys = Object.keys(charts).sort();
  const [selectedChart, setSelectedChart] = useState<string>(chartKeys[0] || '');

  useEffect(() => {
    if (!selectedChart || !charts[selectedChart]) {
      setSelectedChart(chartKeys[0] || '');
    }
  }, [charts, chartKeys, selectedChart]);
  
  if (chartKeys.length === 0) {
    return <div className="chart-placeholder">No hay gráficos disponibles</div>;
  }

  const currentChart = selectedChart ? charts[selectedChart] : undefined;

  return (
    <div className="chart-viewer">
      <div className="chart-tabs">
        {chartKeys.map(key => (
          <button
            key={key}
            className={`chart-tab ${selectedChart === key ? 'active' : ''}`}
            onClick={() => setSelectedChart(key)}
          >
            {_formatChartName(key)}
          </button>
        ))}
      </div>
      <div className="chart-display">
        {currentChart && (
          <img src={currentChart} alt="Chart" className="chart-image" />
        )}
      </div>
    </div>
  );
};

function _formatChartName(key: string): string {
  if (key === 'base_metrics') return 'Métricas Base';
  if (key === 'comparison') return 'Comparación';
  if (key.startsWith('solution_')) {
    return 'Solución: ' + key.replace('solution_', '').toUpperCase();
  }
  return key;
}
