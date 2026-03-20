export interface Source {
  chunk_id: string;
  text: string;
  score: number;
  metadata?: Record<string, any>;
}

export interface ConceptScore {
  concept: string;
  score: number;
}

export interface Explanation {
  concepts: ConceptScore[];
  highlighted_sentences: string[];
}

export interface QueryResponse {
  answer: string;
  sources: Source[];
  explanation?: Explanation;
}

export interface IngestResponse {
  message: string;
  doc_id: string;
  collection_name: string;
  chunks_added: number;
}

export interface CollectionInfo {
  name: string;
  count: number;
}

export interface HealthResponse {
  status: string;
  chroma_connected: boolean;
}
