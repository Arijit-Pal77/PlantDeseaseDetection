import { useState } from 'react';
import { UploadBox } from './components/UploadBox';
import { Loader } from './components/Loader';
import { ResultCard } from './components/ResultCard';
import './App.css';

type Prediction = {
  label: string;
  confidence: number;
};

function App() {
  const [image, setImage] = useState<File | null>(null);
  const [results, setResults] = useState<Prediction[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleUpload = async () => {
    if (!image) return;

    const formData = new FormData();
    formData.append("file", image);

    setLoading(true);
    setError(null);
    setResults([]);

    try {
      const res = await fetch("http://127.0.0.1:8000/predict", {
        method: "POST",
        body: formData,
      });

      if (!res.ok) {
        const errData = await res.json();
        throw new Error(errData.detail || "Failed to analyze image");
      }

      const data = await res.json();
      setResults(data.predictions);
    } catch (err: any) {
      setError(err.message || "An unexpected error occurred.");
    } finally {
      setLoading(false);
    }
  };

  const handleImageSelected = (file: File) => {
    setImage(file);
    setResults([]);
    setError(null);
  };

  return (
    <div className="app-container">
      <div className="glass-panel">
        <div className="header">
          <h1>🌿 Plant Disease Detector</h1>
          <p>Upload a leaf image to instantly detect diseases using our advanced AI model.</p>
        </div>

        <UploadBox onImageSelected={handleImageSelected} loading={loading} />

        {error && (
          <div className="error-message">
            ⚠️ {error}
          </div>
        )}

        {image && !loading && results.length === 0 && (
          <button className="predict-btn" onClick={handleUpload}>
            Analyze Leaf
          </button>
        )}

        {loading && <Loader />}

        <ResultCard predictions={results} />
      </div>
    </div>
  );
}

export default App;
