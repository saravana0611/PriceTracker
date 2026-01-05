import api from './api';
import { Alert, AlertListResponse } from '../types';

export const alertService = {
  async getAlerts(page = 1, perPage = 20): Promise<AlertListResponse> {
    const response = await api.get<AlertListResponse>('/api/alerts', {
      params: {
        skip: (page - 1) * perPage,
        limit: perPage,
      },
    });
    return response.data;
  },
};


