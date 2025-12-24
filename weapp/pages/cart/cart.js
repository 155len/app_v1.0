import { getCartList, updateCart, deleteCart, clearCart, createOrder } from '../../utils/api';

Page({
  data: {
    cartItems: [],
    totalPrice: 0
  },

  onShow() {
    this.loadCart();
  },

  // 加载购物车
  async loadCart() {
    wx.showLoading({ title: '加载中...' });
    
    try {
      const res = await getCartList();
      this.setData({
        cartItems: res.items || [],
        totalPrice: res.total_price
      });
    } catch (err) {
      wx.showToast({
        title: '加载失败',
        icon: 'none'
      });
    } finally {
      wx.hideLoading();
    }
  },

  // 修改数量
  async changeQuantity(e) {
    const { id, action } = e.currentTarget.dataset;
    const item = this.data.cartItems.find(i => i.id == id);
    if (!item) return;

    const newQuantity = action === 'plus' ? item.quantity + 1 : item.quantity - 1;
    
    if (newQuantity < 1) {
      this.deleteItem(e);
      return;
    }

    wx.showLoading({ title: '更新中...' });
    
    try {
      await updateCart(id, newQuantity);
      this.loadCart();
      getApp().getCartCount();
    } catch (err) {
      wx.showToast({
        title: '更新失败',
        icon: 'none'
      });
    } finally {
      wx.hideLoading();
    }
  },

  // 删除商品
  async deleteItem(e) {
    const { id } = e.currentTarget.dataset;
    
    const confirm = await wx.showModal({
      title: '提示',
      content: '确定要删除吗？'
    });
    
    if (!confirm.confirm) return;

    wx.showLoading({ title: '删除中...' });
    
    try {
      await deleteCart(id);
      this.loadCart();
      getApp().getCartCount();
    } catch (err) {
      wx.showToast({
        title: '删除失败',
        icon: 'none'
      });
    } finally {
      wx.hideLoading();
    }
  },

  // 结算
  async checkout() {
    if (!this.data.cartItems.length) return;

    const confirm = await wx.showModal({
      title: '确认订单',
      content: `共${this.data.cartItems.length}件商品，合计¥${this.data.totalPrice}`
    });

    if (!confirm.confirm) return;

    wx.showLoading({ title: '创建订单...', mask: true });

    try {
      const cartIds = this.data.cartItems.map(item => item.id);
      const res = await createOrder(cartIds);
      
      wx.showToast({
        title: '订单创建成功',
        icon: 'success'
      });

      // 跳转到订单详情
      setTimeout(() => {
        wx.redirectTo({
          url: `/pages/order-detail/order-detail?id=${res.order.id}`
        });
      }, 1500);
    } catch (err) {
      wx.showToast({
        title: '订单创建失败',
        icon: 'none'
      });
    } finally {
      wx.hideLoading();
    }
  },

  goToMenu() {
    wx.switchTab({
      url: '/pages/index/index'
    });
  }
});
