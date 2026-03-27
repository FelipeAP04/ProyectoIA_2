import React, { useState } from 'react';
import './MazePicker.css';

interface Props {
  onFileSelected: (file: File) => void;
  loading: boolean;
}

export const MazePicker: React.FC<Props> = ({ onFileSelected, loading }) => {
  const [isDragOver, setIsDragOver] = useState(false);

  const submitFile = (file: File) => {
    const isTxt = file.name.toLowerCase().endsWith('.txt');
    if (!isTxt || loading) {
      return;
    }
    onFileSelected(file);
  };

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.currentTarget.files?.[0];
    if (file) {
      submitFile(file);
    }
  };

  const handleDragOver = (e: React.DragEvent<HTMLLabelElement>) => {
    e.preventDefault();
    if (!loading) {
      setIsDragOver(true);
    }
  };

  const handleDragLeave = (e: React.DragEvent<HTMLLabelElement>) => {
    e.preventDefault();
    setIsDragOver(false);
  };

  const handleDrop = (e: React.DragEvent<HTMLLabelElement>) => {
    e.preventDefault();
    setIsDragOver(false);

    const file = e.dataTransfer.files?.[0];
    if (file) {
      submitFile(file);
    }
  };

  return (
    <div className="maze-picker">
      <label
        htmlFor="maze-upload"
        className={`upload-label ${isDragOver ? 'drag-over' : ''} ${loading ? 'disabled' : ''}`}
        onDragOver={handleDragOver}
        onDragLeave={handleDragLeave}
        onDrop={handleDrop}
      >
        <input
          id="maze-upload"
          type="file"
          accept=".txt"
          onChange={handleFileChange}
          disabled={loading}
          style={{ display: 'none' }}
        />
        <span className={`upload-button ${loading ? 'loading' : ''}`}>
          {loading ? 'Procesando...' : isDragOver ? 'Suelta el archivo .txt aqui' : 'Seleccionar o arrastrar laberinto (.txt)'}
        </span>
      </label>
    </div>
  );
};
