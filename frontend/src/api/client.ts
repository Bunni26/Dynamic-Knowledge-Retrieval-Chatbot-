import axios from 'axios';
import type { QueryResponse, IngestResponse, CollectionInfo, HealthResponse } from '../types';

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

const client = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const api = {
  health: async (): Promise<HealthResponse> => {
    const response = await client.get<HealthResponse>('/health');
    return response.data;
  },

  query: async (
    query: string,
    collectionName: string = 'default',
    topK: number = 4
  ): Promise<QueryResponse> => {
    const response = await client.post<QueryResponse>('/api/query', {
      query,
      collection_name: collectionName,
      top_k: topK,
    });
    return response.data;
  },

  ingest: async (file: File, collectionName: string = 'default'): Promise<IngestResponse> => {
    const formData = new FormData();
    formData.append('file', file);
    formData.append('collection_name', collectionName);

    const response = await client.post<IngestResponse>('/api/ingest', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
    return response.data;
  },

  listCollections: async (): Promise<CollectionInfo[]> => {
    const response = await client.get<CollectionInfo[]>('/api/collections');
    return response.data;
  },

  deleteCollection: async (collectionName: string): Promise<void> => {
    await client.delete(`/api/collections/${collectionName}`);
  },
};
