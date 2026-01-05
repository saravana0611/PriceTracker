import { useState, useEffect } from 'react';
import { X } from 'lucide-react';
import { Product, ProductCreate } from '../types';

interface EditProductModalProps {
  product: Product;
  onClose: () => void;
  onUpdate: (id: number, data: Partial<ProductCreate>) => Promise<void>;
}

export default function EditProductModal({
  product,
  onClose,
  onUpdate,
}: EditProductModalProps) {
  const [thresholdPercent, setThresholdPercent] = useState<number | undefined>(
    product.alert_threshold_percent
  );
  const [thresholdAmount, setThresholdAmount] = useState<number | undefined>(
    product.alert_threshold_amount
  );
  const [isActive, setIsActive] = useState(product.is_active);
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    try {
      await onUpdate(product.id, {
        alert_threshold_percent: thresholdPercent,
        alert_threshold_amount: thresholdAmount,
        is_active: isActive,
      });
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 p-4">
      <div className="bg-white rounded-2xl shadow-2xl max-w-md w-full animate-slide-up">
        <div className="flex items-center justify-between p-6 border-b border-gray-200">
          <h2 className="text-xl font-bold text-gray-900">Edit Product</h2>
          <button
            onClick={onClose}
            className="p-2 hover:bg-gray-100 rounded-lg transition-colors"
          >
            <X className="h-5 w-5 text-gray-500" />
          </button>
        </div>

        <form onSubmit={handleSubmit} className="p-6 space-y-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Product Title
            </label>
            <p className="text-gray-600">{product.product_title || 'N/A'}</p>
          </div>

          <div className="grid grid-cols-2 gap-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Alert % Drop
              </label>
              <input
                type="number"
                value={thresholdPercent || ''}
                onChange={(e) =>
                  setThresholdPercent(e.target.value ? parseFloat(e.target.value) : undefined)
                }
                className="input-field"
                placeholder="10"
                min="0"
                max="100"
                step="0.1"
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Alert $ Drop
              </label>
              <input
                type="number"
                value={thresholdAmount || ''}
                onChange={(e) =>
                  setThresholdAmount(e.target.value ? parseFloat(e.target.value) : undefined)
                }
                className="input-field"
                placeholder="5.00"
                min="0"
                step="0.01"
              />
            </div>
          </div>

          <div>
            <label className="flex items-center space-x-2">
              <input
                type="checkbox"
                checked={isActive}
                onChange={(e) => setIsActive(e.target.checked)}
                className="w-4 h-4 text-primary-600 rounded focus:ring-primary-500"
              />
              <span className="text-sm font-medium text-gray-700">Active tracking</span>
            </label>
          </div>

          <div className="flex items-center justify-end space-x-3 pt-4 border-t border-gray-200">
            <button
              type="button"
              onClick={onClose}
              className="btn-secondary"
              disabled={loading}
            >
              Cancel
            </button>
            <button type="submit" className="btn-primary" disabled={loading}>
              {loading ? 'Updating...' : 'Update Product'}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}

