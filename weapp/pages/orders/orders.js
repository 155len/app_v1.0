import { getOrders, completeOrder } from '../../utils/api';

Page({
  data: {
    orders: [],
    isLoading: false
  },

  onShow() {
    this.loadOrders();
  },

  async loadOrders() {
    this.setData({ isLoading: true });
    
    try {
      const res = await getOrders();
      this.setData({
        orders: res.results || res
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

  goToDetail(e) {
    const { id } = e.currentTarget.dataset;
    wx.navigateTo({
      url: `/pages/order-detail/order-detail?id=${id}`
    });
  },

  async completeOrder(e) {
    const { id } = e.currentTarget.dataset;
    
    const confirm = await wx.showModal({
      title: '确认完成',
      content: '是否标记此订单为已完成？'
    });

    if (!confirm.confirm) return;

    wx.showLoading({ title: '操作中...' });
    
    try {
      await completeOrder(id);
      wx.showToast({ title: '操作成功', icon: 'success' });
      this.loadOrders();
    } catch (err) {
      wx.showToast({ title: '操作失败', icon: 'none' });
    } finally {
      wx.hideLoading();
    }
  },

  stopPropagation() {
    // 阻止事件冒泡
  }
});
