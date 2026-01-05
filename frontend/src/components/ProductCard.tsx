import { Product } from '../types';
import { ExternalLink, TrendingDown, TrendingUp, Trash2, Edit } from 'lucide-react';
import { formatPrice } from '../utils/format';

interface ProductCardProps {
  product: Product;
  onDelete: (id: number) => void;
  onEdit: (product: Product) => void;
}

export default function ProductCard({ product, onDelete, onEdit }: ProductCardProps) {
  const priceChange = product.price_change_percent || 0;
  const isPriceDown = priceChange < 0;
  const retailerColors: Record<string, string> = {
    amazon: 'bg-yellow-100 text-yellow-800',
    ebay: 'bg-blue-100 text-blue-800',
    walmart: 'bg-blue-100 text-blue-800',
    target: 'bg-red-100 text-red-800',
    bestbuy: 'bg-yellow-100 text-yellow-800',
  };

  return (
    <div className="card group hover:scale-[1.02] transition-transform duration-200">
      <div className="flex items-start justify-between mb-4">
        <div className="flex-1">
          <div className="flex items-center space-x-2 mb-2">
            <span className={`px-2 py-1 rounded-md text-xs font-semibold ${retailerColors[product.retailer] || 'bg-gray-100 text-gray-800'}`}>
              {product.retailer.toUpperCase()}
            </span>
            {product.is_active ? (
              <span className="px-2 py-1 rounded-md text-xs font-semibold bg-green-100 text-green-800">
                Active
              </span>
            ) : (
              <span className="px-2 py-1 rounded-md text-xs font-semibold bg-gray-100 text-gray-800">
                Inactive
              </span>
            )}
          </div>
          <h3 className="text-lg font-semibold text-gray-900 mb-2 line-clamp-2">
            {product.product_title || 'Product'}
          </h3>
        </div>
        {product.product_image_url && (
          <img
            src={product.product_image_url}
            alt={product.product_title}
            className="w-20 h-20 object-cover rounded-lg ml-4"
          />
        )}
      </div>

      <div className="flex items-center justify-between mb-4">
        <div>
          <p className="text-2xl font-bold text-gray-900">
            {product.current_price ? formatPrice(product.current_price, product.currency) : 'N/A'}
          </p>
          {priceChange !== 0 && (
            <div className={`flex items-center space-x-1 mt-1 ${isPriceDown ? 'text-green-600' : 'text-red-600'}`}>
              {isPriceDown ? (
                <TrendingDown className="h-4 w-4" />
              ) : (
                <TrendingUp className="h-4 w-4" />
              )}
              <span className="text-sm font-medium">
                {isPriceDown ? '' : '+'}{priceChange.toFixed(2)}%
              </span>
            </div>
          )}
        </div>
      </div>

      <div className="flex items-center justify-between pt-4 border-t border-gray-200">
        <a
          href={product.product_url}
          target="_blank"
          rel="noopener noreferrer"
          className="text-primary-600 hover:text-primary-700 text-sm font-medium flex items-center space-x-1"
        >
          <span>View Product</span>
          <ExternalLink className="h-3 w-3" />
        </a>
        <div className="flex items-center space-x-2">
          <button
            onClick={() => onEdit(product)}
            className="p-2 text-gray-600 hover:text-primary-600 hover:bg-primary-50 rounded-lg transition-colors"
            title="Edit"
          >
            <Edit className="h-4 w-4" />
          </button>
          <button
            onClick={() => onDelete(product.id)}
            className="p-2 text-gray-600 hover:text-red-600 hover:bg-red-50 rounded-lg transition-colors"
            title="Delete"
          >
            <Trash2 className="h-4 w-4" />
          </button>
        </div>
      </div>
    </div>
  );
}


