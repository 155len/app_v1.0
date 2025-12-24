App({
  globalData: {
    userInfo: null,
    hasUserInfo: false,
    token: null,
    apiBaseUrl: 'http://192.168.1.74:6006/api', // 修改为实际后端地址
    partner: null
  },

  onLaunch() {
    // 从本地存储恢复登录态
    const token = wx.getStorageSync('token');
    if (token) {
      this.globalData.token = token;
      this.getUserProfile();
    }
  },

  // 统一请求封装
  async request(options) {
    const token = wx.getStorageSync('token');
    const header = {
      'content-type': 'application/json',
      ...options.header
    };
    
    if (token) {
      header['Authorization'] = `Bearer ${token}`;
    }

    return new Promise((resolve, reject) => {
      wx.request({
        url: this.globalData.apiBaseUrl + options.url,
        method: options.method || 'GET',
        data: options.data || {},
        header: header,
        success: (res) => {
          if (res.statusCode === 401) {
            // Token过期，重新登录
            this.clearAuth();
            wx.reLaunch({
              url: '/pages/user/user'
            });
            reject(new Error('登录过期'));
          } else if (res.statusCode >= 400) {
            reject(new Error(res.data.error || '请求失败'));
          } else {
            resolve(res.data);
          }
        },
        fail: (err) => {
          wx.showToast({
            title: '网络错误',
            icon: 'none'
          });
          reject(err);
        }
      });
    });
  },

  // 获取用户信息
  async getUserProfile() {
    try {
      const res = await this.request({
        url: '/auth/profile/',
        method: 'GET'
      });
      this.globalData.userInfo = res;
      this.globalData.partner = res.partner_info;
      return res;
    } catch (err) {
      console.error('获取用户信息失败:', err);
    }
  },

  // 保存登录态
  setAuth(token, userInfo) {
    this.globalData.token = token;
    this.globalData.userInfo = userInfo;
    this.globalData.hasUserInfo = true;
    wx.setStorageSync('token', token);
  },

  // 清除登录态
  clearAuth() {
    this.globalData.token = null;
    this.globalData.userInfo = null;
    this.globalData.hasUserInfo = false;
    this.globalData.partner = null;
    wx.removeStorageSync('token');
  },

  // 获取购物车数量
  async getCartCount() {
    try {
      const res = await this.request({
        url: '/cart/',
        method: 'GET'
      });
      const count = res.items.reduce((sum, item) => sum + item.quantity, 0);
      wx.setTabBarBadge({
        index: 1,
        text: count.toString()
      }).catch(() => {});
      return count;
    } catch {
      wx.removeTabBarBadge({
        index: 1
      }).catch(() => {});
      return 0;
    }
  }
});
