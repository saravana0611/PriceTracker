import api from './api';
import { Product, ProductCreate, ProductDetail, ProductListResponse } from '../types';

export const productService = {
  async getProducts(page = 1, perPage = 20, isActive?: boolean): Promise<ProductListResponse> {
    const params: any = {
      skip: (page - 1) * perPage,
      limit: perPage,
    };
    if (isActive !== undefined) {
      params.is_active = isActive;
    }
    const response = await api.get<ProductListResponse>('/api/products', { params });
    return response.data;
  },

  async getProduct(productId: number): Promise<ProductDetail> {
    const response = await api.get<ProductDetail>(`/api/products/${productId}`);
    return response.data;
  },

  async addProduct(productData: ProductCreate): Promise<Product> {
    const response = await api.post<Product>('/api/products', productData);
    return response.data;
  },

  async updateProduct(productId: number, productData: Partial<ProductCreate>): Promise<Product> {
    const response = await api.put<Product>(`/api/products/${productId}`, productData);
    return response.data;
  },

  async deleteProduct(productId: number): Promise<void> {
    await api.delete(`/api/products/${productId}`);
  },
};


