import { useState } from 'react';
import { api } from '../api/client';
import type { QueryResponse } from '../types';

export const useQuery = () => {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [response, setResponse] = useState<QueryResponse | null>(null);

  const executeQuery = async (
    query: string,
    collectionName: string = 'default',
    topK: number = 4
  ) => {
    setLoading(true);
    setError(null);
    
    try {
      const result = await api.query(query, collectionName, topK);
      setResponse(result);
      return result;
    } catch (err: any) {
      const errorMessage = err.response?.data?.detail || err.message || 'Query failed';
      setError(errorMessage);
      throw err;
    } finally {
      setLoading(false);
    }
  };

  return {
    loading,
    error,
    response,
    executeQuery,
  };
};
