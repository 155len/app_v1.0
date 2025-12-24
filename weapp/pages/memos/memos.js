import { getMemos, deleteMemo, completeMemo, subscribeReminder } from '../../utils/api';
import { TEMPLATE_IDS } from '../../utils/constants';

Page({
  data: {
    memos: [],
    currentFilter: 'all',
    isLoading: false
  },

  onShow() {
    this.loadMemos();
  },

  async loadMemos() {
    this.setData({ isLoading: true });
    
    try {
      const params = {};
      if (this.data.currentFilter !== 'all') {
        if (this.data.currentFilter === 'pending') {
          params.is_completed = false;
        } else {
          params.category = this.data.currentFilter;
        }
      }
      
      const res = await getMemos(params);
      this.setData({
        memos: res.results || res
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

  switchFilter(e) {
    const filter = e.currentTarget.dataset.filter;
    this.setData({ currentFilter: filter });
    this.loadMemos();
  },

  addMemo() {
    wx.navigateTo({
      url: '/pages/memo-add/memo-add'
    });
  },

  editMemo(e) {
    const { id } = e.currentTarget.dataset;
    wx.navigateTo({
      url: `/pages/memo-add/memo-add?id=${id}`
    });
  },

  async deleteMemo(e) {
    const { id } = e.currentTarget.dataset;
    
    const confirm = await wx.showModal({
      title: '提示',
      content: '确定删除这条备忘吗？'
    });

    if (!confirm.confirm) return;

    wx.showLoading({ title: '删除中...' });
    
    try {
      await deleteMemo(id);
      wx.showToast({ title: '删除成功', icon: 'success' });
      this.loadMemos();
    } catch (err) {
      wx.showToast({ title: '删除失败', icon: 'none' });
    } finally {
      wx.hideLoading();
    }
  },

  async toggleComplete(e) {
    const { id } = e.currentTarget.dataset;
    const memo = this.data.memos.find(m => m.id == id);
    
    wx.showLoading({ title: '更新中...' });
    
    try {
      await completeMemo(id, !memo.is_completed);
      this.loadMemos();
    } catch (err) {
      wx.showToast({ title: '更新失败', icon: 'none' });
    } finally {
      wx.hideLoading();
    }
  },

  stopPropagation() {
    // 阻止冒泡
  }
});
