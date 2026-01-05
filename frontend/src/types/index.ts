export interface User {
  id: number;
  email: string;
  full_name?: string;
  is_verified: boolean;
  is_premium: boolean;
  created_at: string;
}

export interface UserProfile extends User {
  products_tracked: number;
  products_limit: number;
}

export interface Token {
  access_token: string;
  token_type: string;
  user: User;
}

export interface Product {
  id: number;
  retailer: string;
  product_url: string;
  product_title?: string;
  product_image_url?: string;
  current_price?: number;
  currency: string;
  alert_threshold_percent?: number;
  alert_threshold_amount?: number;
  is_active: boolean;
  last_checked_at?: string;
  created_at: string;
  price_change_24h?: number;
  price_change_percent?: number;
}

export interface ProductCreate {
  product_url: string;
  alert_threshold_percent?: number;
  alert_threshold_amount?: number;
}

export interface PriceHistoryItem {
  price: number;
  recorded_at: string;
}

export interface ProductDetail extends Product {
  price_history: PriceHistoryItem[];
}

export interface ProductListResponse {
  products: Product[];
  total: number;
  page: number;
  per_page: number;
}

export interface Alert {
  id: number;
  product_id: number;
  product_title?: string;
  old_price: number;
  new_price: number;
  price_change_percent?: number;
  alert_type: string;
  is_sent: boolean;
  sent_at?: string;
  created_at: string;
}

export interface AlertListResponse {
  alerts: Alert[];
  total: number;
}


