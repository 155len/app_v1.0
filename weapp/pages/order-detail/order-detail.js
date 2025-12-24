import { getOrders, completeOrder } from '../../utils/api';

Page({
  data: {
    order: null,
    isLoading: false
  },

  onLoad(options) {
    const { id } = options;
    if (id) {
      this.loadOrderDetail(id);
    }
  },

  async loadOrderDetail(orderId) {
    this.setData({ isLoading: true });
    
    try {
      // 获取订单详情
      const res = await getOrders();
      const order = res.results?.find(o => o.id == orderId) || res.find(o => o.id == orderId);
      
      if (order) {
        this.setData({ order });
      } else {
        throw new Error('订单不存在');
      }
    } catch (err) {
      wx.showToast({
        title: '加载失败',
        icon: 'none'
      });
      setTimeout(() => {
        wx.navigateBack();
      }, 1500);
    } finally {
      this.setData({ isLoading: false });
    }
  },

  async completeOrder() {
    const { id: orderId } = this.data.order;
    
    const confirm = await wx.showModal({
      title: '确认完成',
      content: '是否标记此订单为已完成？'
    });

    if (!confirm.confirm) return;

    wx.showLoading({ title: '操作中...' });
    
    try {
      await completeOrder(orderId);
      wx.showToast({ title: '操作成功', icon: 'success' });
      this.loadOrderDetail(orderId);
    } catch (err) {
      wx.showToast({ title: '操作失败', icon: 'none' });
    } finally {
      wx.hideLoading();
    }
  }
});
