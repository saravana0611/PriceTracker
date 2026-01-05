import { useState, useEffect } from 'react';
import { useAuthStore } from '../store/authStore';
import { productService } from '../services/products';
import { Product, ProductCreate } from '../types';
import ProductCard from '../components/ProductCard';
import AddProductModal from '../components/AddProductModal';
import EditProductModal from '../components/EditProductModal';
import { Plus, TrendingUp, Package, DollarSign } from 'lucide-react';
import toast from 'react-hot-toast';
import { userService } from '../services/user';
import { UserProfile } from '../types';

export default function Dashboard() {
  const { user } = useAuthStore();
  const [products, setProducts] = useState<Product[]>([]);
  const [profile, setProfile] = useState<UserProfile | null>(null);
  const [loading, setLoading] = useState(true);
  const [showAddModal, setShowAddModal] = useState(false);
  const [editingProduct, setEditingProduct] = useState<Product | null>(null);

  useEffect(() => {
    loadData();
  }, []);

  const loadData = async () => {
    try {
      setLoading(true);
      const [productsData, profileData] = await Promise.all([
        productService.getProducts(1, 100),
        userService.getProfile(),
      ]);
      setProducts(productsData.products);
      setProfile(profileData);
    } catch (error) {
      toast.error('Failed to load data');
    } finally {
      setLoading(false);
    }
  };

  const handleAddProduct = async (productData: ProductCreate) => {
    try {
      const newProduct = await productService.addProduct(productData);
      setProducts([newProduct, ...products]);
      setShowAddModal(false);
      toast.success('Product added successfully!');
      loadData(); // Reload to get updated count
    } catch (error: any) {
      toast.error(error.response?.data?.detail || 'Failed to add product');
    }
  };

  const handleDeleteProduct = async (id: number) => {
    if (!confirm('Are you sure you want to delete this product?')) return;

    try {
      await productService.deleteProduct(id);
      setProducts(products.filter((p) => p.id !== id));
      toast.success('Product deleted');
      loadData();
    } catch (error) {
      toast.error('Failed to delete product');
    }
  };

  const handleUpdateProduct = async (id: number, data: Partial<ProductCreate & { is_active?: boolean }>) => {
    try {
      const updated = await productService.updateProduct(id, data);
      setProducts(products.map((p) => (p.id === id ? updated : p)));
      setEditingProduct(null);
      toast.success('Product updated');
    } catch (error) {
      toast.error('Failed to update product');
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
      {/* Header */}
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold text-gray-900">Dashboard</h1>
          <p className="text-gray-600 mt-1">Track your favorite products and save money</p>
        </div>
        <button
          onClick={() => setShowAddModal(true)}
          className="btn-primary flex items-center space-x-2"
        >
          <Plus className="h-5 w-5" />
          <span>Add Product</span>
        </button>
      </div>

      {/* Stats */}
      {profile && (
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          <div className="card bg-gradient-to-br from-primary-500 to-primary-600 text-white">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-primary-100 text-sm font-medium">Products Tracked</p>
                <p className="text-3xl font-bold mt-1">
                  {profile.products_tracked} / {profile.products_limit}
                </p>
              </div>
              <Package className="h-12 w-12 text-primary-200" />
            </div>
          </div>

          <div className="card bg-gradient-to-br from-green-500 to-green-600 text-white">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-green-100 text-sm font-medium">Active Products</p>
                <p className="text-3xl font-bold mt-1">
                  {products.filter((p) => p.is_active).length}
                </p>
              </div>
              <TrendingUp className="h-12 w-12 text-green-200" />
            </div>
          </div>

          <div className="card bg-gradient-to-br from-purple-500 to-purple-600 text-white">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-purple-100 text-sm font-medium">Total Value</p>
                <p className="text-3xl font-bold mt-1">
                  ${products.reduce((sum, p) => sum + (p.current_price || 0), 0).toFixed(2)}
                </p>
              </div>
              <DollarSign className="h-12 w-12 text-purple-200" />
            </div>
          </div>
        </div>
      )}

      {/* Products Grid */}
      {products.length === 0 ? (
        <div className="card text-center py-12">
          <Package className="h-16 w-16 text-gray-400 mx-auto mb-4" />
          <h3 className="text-xl font-semibold text-gray-900 mb-2">No products yet</h3>
          <p className="text-gray-600 mb-6">Start tracking products to see them here</p>
          <button onClick={() => setShowAddModal(true)} className="btn-primary">
            Add Your First Product
          </button>
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {products.map((product) => (
            <ProductCard
              key={product.id}
              product={product}
              onDelete={handleDeleteProduct}
              onEdit={setEditingProduct}
            />
          ))}
        </div>
      )}

      {/* Modals */}
      {showAddModal && (
        <AddProductModal
          onClose={() => setShowAddModal(false)}
          onAdd={handleAddProduct}
          productLimit={profile?.products_limit || 10}
          currentCount={products.length}
        />
      )}

      {editingProduct && (
        <EditProductModal
          product={editingProduct}
          onClose={() => setEditingProduct(null)}
          onUpdate={handleUpdateProduct}
        />
      )}
    </div>
  );
}

