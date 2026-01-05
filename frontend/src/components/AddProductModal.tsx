import { useState } from 'react';
import { X, Link as LinkIcon } from 'lucide-react';
import { ProductCreate } from '../types';
import toast from 'react-hot-toast';

interface AddProductModalProps {
  onClose: () => void;
  onAdd: (product: ProductCreate) => Promise<void>;
  productLimit: number;
  currentCount: number;
}

export default function AddProductModal({
  onClose,
  onAdd,
  productLimit,
  currentCount,
}: AddProductModalProps) {
  const [productUrl, setProductUrl] = useState('');
  const [thresholdPercent, setThresholdPercent] = useState<number | undefined>();
  const [thresholdAmount, setThresholdAmount] = useState<number | undefined>();
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    if (currentCount >= productLimit) {
      toast.error(`You've reached your limit of ${productLimit} products`);
      return;
    }

    if (!productUrl.trim()) {
      toast.error('Please enter a product URL');
      return;
    }

    setLoading(true);
    try {
      await onAdd({
        product_url: productUrl.trim(),
        alert_threshold_percent: thresholdPercent,
        alert_threshold_amount: thresholdAmount,
      });
      setProductUrl('');
      setThresholdPercent(undefined);
      setThresholdAmount(undefined);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 p-4">
      <div className="bg-white rounded-2xl shadow-2xl max-w-md w-full animate-slide-up">
        <div className="flex items-center justify-between p-6 border-b border-gray-200">
          <h2 className="text-xl font-bold text-gray-900">Add Product to Track</h2>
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
              Product URL
            </label>
            <div className="relative">
              <LinkIcon className="absolute left-3 top-1/2 transform -translate-y-1/2 h-5 w-5 text-gray-400" />
              <input
                type="url"
                value={productUrl}
                onChange={(e) => setProductUrl(e.target.value)}
                className="input-field pl-10"
                placeholder="https://www.amazon.com/..."
                required
              />
            </div>
            <p className="text-xs text-gray-500 mt-1">
              Supports Amazon, eBay, Walmart, Target, Best Buy
            </p>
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
              <p className="text-xs text-gray-500 mt-1">Alert when price drops by %</p>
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
              <p className="text-xs text-gray-500 mt-1">Alert when price drops by $</p>
            </div>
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
              {loading ? 'Adding...' : 'Add Product'}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}


