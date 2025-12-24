import { wechatLogin, logout } from '../../utils/auth';

Page({
  data: {
    hasUserInfo: false,
    userInfo: null,
    partner: null
  },

  onShow() {
    this.initPage();
  },

  async initPage() {
    const app = getApp();
    this.setData({
      hasUserInfo: app.globalData.hasUserInfo,
      userInfo: app.globalData.userInfo,
      partner: app.globalData.partner
    });
  },

  async handleLogin() {
    wx.showLoading({ title: '登录中...' });
    
    try {
      const res = await wechatLogin();
      const app = getApp();
      app.setAuth(res.token, res.userInfo);
      
      this.setData({
        hasUserInfo: true,
        userInfo: res.userInfo,
        partner: res.userInfo.partner_info
      });
      
      wx.showToast({
        title: '登录成功',
        icon: 'success'
      });
    } catch (err) {
      wx.showToast({
        title: '登录失败',
        icon: 'none'
      });
    } finally {
      wx.hideLoading();
    }
  },

  handleLogout() {
    wx.showModal({
      title: '确认退出',
      content: '确定要退出登录吗？',
      success: (res) => {
        if (res.confirm) {
          logout();
        }
      }
    });
  },

  goToPartner() {
    if (!this.data.hasUserInfo) {
      wx.showToast({ title: '请先登录', icon: 'none' });
      return;
    }
    wx.navigateTo({
      url: '/pages/partner/partner'
    });
  },

  goToOrders() {
    wx.navigateTo({
      url: '/pages/orders/orders'
    });
  },

  goToMemos() {
    wx.switchTab({
      url: '/pages/memos/memos'
    });
  }
});
