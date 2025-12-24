import { getDishes } from '../../utils/api';

Page({
  data: {
    keyword: '',
    searchResults: [],
    searched: false
  },

  onInput(e) {
    this.setData({ keyword: e.detail.value });
  },

  async doSearch() {
    if (!this.data.keyword.trim()) {
      wx.showToast({ title: '请输入关键词', icon: 'none' });
      return;
    }

    wx.showLoading({ title: '搜索中...' });

    try {
      const res = await getDishes({ search: this.data.keyword });
      this.setData({
        searchResults: res.results || res,
        searched: true
      });
    } catch (err) {
      wx.showToast({ title: '搜索失败', icon: 'none' });
    } finally {
      wx.hideLoading();
    }
  },

  async addToCart(e) {
    const { dishId } = e.detail;
    // 复用首页的添加逻辑
    const pages = getCurrentPages();
    const indexPage = pages.find(p => p.route === 'pages/index/index');
    if (indexPage) {
      indexPage.addToCart(e);
    }
  }
});
