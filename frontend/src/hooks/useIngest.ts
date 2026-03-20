import { useState } from 'react';
import { api } from '../api/client';
import type { IngestResponse } from '../types';

export const useIngest = () => {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [progress, setProgress] = useState(0);

  const ingestFile = async (file: File, collectionName: string = 'default') => {
    setLoading(true);
    setError(null);
    setProgress(0);

    try {
      setProgress(50);
      const result = await api.ingest(file, collectionName);
      setProgress(100);
      return result;
    } catch (err: any) {
      const errorMessage = err.response?.data?.detail || err.message || 'Upload failed';
      setError(errorMessage);
      throw err;
    } finally {
      setLoading(false);
    }
  };

  return {
    loading,
    error,
    progress,
    ingestFile,
  };
};
