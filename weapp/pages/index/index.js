import { getDishes, addToCart } from '../../utils/api';
import { getCartList } from '../../utils/api';

Page({
  data: {
    dishes: [],
    categories: [
      { value: 'chinese', label: '中餐' },
      { value: 'western', label: '西餐' },
      { value: 'drink', label: '饮品' },
      { value: 'snack', label: '小吃' },
      { value: 'dessert', label: '甜品' }
    ],
    currentCategory: 'all',
    page: 1,
    isLoading: false,
    hasMore: true,
    cartCount: 0
  },

  onShow() {
    this.loadDishes();
    this.loadCartCount();
  },

  // 加载菜品
  async loadDishes(reset = true) {
    if (this.data.isLoading) return;
    
    this.setData({ isLoading: true });
    
    try {
      const params = {};
      if (this.data.currentCategory !== 'all') {
        params.category = this.data.currentCategory;
      }
      if (!reset) {
        params.page = this.data.page;
      }

      const res = await getDishes(params);
      const newDishes = reset ? res.results || res : [...this.data.dishes, ...(res.results || res)];
      
      this.setData({
        dishes: newDishes,
        page: reset ? 1 : this.data.page + 1,
        hasMore: res.next ? true : false
      });
    } catch (err) {
      wx.showToast({
        title: '加载失败',
        icon: 'none'
      });
    } finally {
      this.setData({ isLoading: false });
    }
  },

  // 切换分类
  switchCategory(e) {
    const category = e.currentTarget.dataset.category;
    this.setData({
      currentCategory: category,
      page: 1
    });
    this.loadDishes();
  },

  // 搜索
  goToSearch() {
    wx.navigateTo({
      url: '/pages/search/search'
    });
  },

  // 上传菜品
  uploadDish() {
    wx.navigateTo({
      url: '/pages/dish-upload/dish-upload'
    });
  },

  // 添加到购物车
  async addToCart(e) {
    const { dishId } = e.detail;
    
    wx.showLoading({
      title: '添加中...',
      mask: true
    });

    try {
      // 显示数量选择弹窗
      const quantity = await this.showQuantityModal();
      if (!quantity) {
        wx.hideLoading();
        return;
      }

      await addToCart(dishId, quantity);
      
      wx.showToast({
        title: '已加入购物车',
        icon: 'success'
      });
      
      this.loadCartCount();
    } catch (err) {
      wx.showToast({
        title: err.message || '添加失败',
        icon: 'none'
      });
    } finally {
      wx.hideLoading();
    }
  },

  // 显示数量选择弹窗
  showQuantityModal() {
    return new Promise((resolve) => {
      wx.showModal({
        title: '选择数量',
        editable: true,
        placeholderText: '请输入数量',
        success: (res) => {
          if (res.confirm && res.content) {
            const quantity = parseInt(res.content);
            if (quantity > 0) {
              resolve(quantity);
            } else {
              wx.showToast({
                title: '请输入有效数量',
                icon: 'none'
              });
              resolve(0);
            }
          } else {
            resolve(0);
          }
        }
      });
    });
  },

  // 加载购物车数量
  async loadCartCount() {
    const count = await getApp().getCartCount();
    this.setData({ cartCount: count });
  },

  // 前往购物车
  goToCart() {
    wx.navigateTo({
      url: '/pages/cart/cart'
    });
  },

  // 加载更多
  loadMore() {
    if (this.data.hasMore && !this.data.isLoading) {
      this.loadDishes(false);
    }
  }
});
