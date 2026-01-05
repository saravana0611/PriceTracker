import { useState, useEffect } from 'react';
import { alertService } from '../services/alerts';
import { Alert } from '../types';
import { Bell, TrendingDown, TrendingUp, ExternalLink } from 'lucide-react';
import { formatPrice, formatDateTime } from '../utils/format';
import toast from 'react-hot-toast';

export default function Alerts() {
  const [alerts, setAlerts] = useState<Alert[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadAlerts();
  }, []);

  const loadAlerts = async () => {
    try {
      setLoading(true);
      const data = await alertService.getAlerts(1, 100);
      setAlerts(data.alerts);
    } catch (error) {
      toast.error('Failed to load alerts');
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600"></div>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold text-gray-900">Price Alerts</h1>
        <p className="text-gray-600 mt-1">Your price drop notifications</p>
      </div>

      {alerts.length === 0 ? (
        <div className="card text-center py-12">
          <Bell className="h-16 w-16 text-gray-400 mx-auto mb-4" />
          <h3 className="text-xl font-semibold text-gray-900 mb-2">No alerts yet</h3>
          <p className="text-gray-600">You'll receive alerts when tracked products drop in price</p>
        </div>
      ) : (
        <div className="space-y-4">
          {alerts.map((alert) => {
            const isPriceDown = (alert.price_change_percent || 0) < 0;
            return (
              <div
                key={alert.id}
                className="card hover:shadow-lg transition-shadow"
              >
                <div className="flex items-start justify-between">
                  <div className="flex-1">
                    <h3 className="text-lg font-semibold text-gray-900 mb-2">
                      {alert.product_title || 'Product'}
                    </h3>
                    <div className="flex items-center space-x-4 mb-3">
                      <div>
                        <p className="text-sm text-gray-600">Old Price</p>
                        <p className="text-lg font-semibold text-gray-400 line-through">
                          {formatPrice(alert.old_price)}
                        </p>
                      </div>
                      <div>
                        <p className="text-sm text-gray-600">New Price</p>
                        <p
                          className={`text-2xl font-bold ${
                            isPriceDown ? 'text-green-600' : 'text-red-600'
                          }`}
                        >
                          {formatPrice(alert.new_price)}
                        </p>
                      </div>
                      <div className="flex items-center space-x-1">
                        {isPriceDown ? (
                          <TrendingDown className="h-5 w-5 text-green-600" />
                        ) : (
                          <TrendingUp className="h-5 w-5 text-red-600" />
                        )}
                        <span
                          className={`text-lg font-semibold ${
                            isPriceDown ? 'text-green-600' : 'text-red-600'
                          }`}
                        >
                          {isPriceDown ? '' : '+'}
                          {alert.price_change_percent?.toFixed(2)}%
                        </span>
                      </div>
                    </div>
                    <p className="text-sm text-gray-500">
                      {formatDateTime(alert.created_at)}
                    </p>
                  </div>
                </div>
              </div>
            );
          })}
        </div>
      )}
    </div>
  );
}


