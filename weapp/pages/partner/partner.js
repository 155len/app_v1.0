import { bindPartner } from '../../utils/api';

Page({
  data: {
    inviteCode: '',
    inputInviteCode: '',
    partner: null
  },

  onShow() {
    this.initData();
  },

  initData() {
    const app = getApp();
    const userInfo = app.globalData.userInfo;
    
    if (userInfo) {
      this.setData({
        inviteCode: userInfo.openid || userInfo.id,
        partner: userInfo.partner_info
      });
    }
  },

  onInputInviteCode(e) {
    this.setData({
      inputInviteCode: e.detail.value
    });
  },

  copyInviteCode() {
    wx.setClipboardData({
      data: this.data.inviteCode,
      success: () => {
        wx.showToast({
          title: '已复制',
          icon: 'success'
        });
      }
    });
  },

  async bindPartner() {
    if (!this.data.inputInviteCode) {
      wx.showToast({ title: '请输入邀请码', icon: 'none' });
      return;
    }

    if (this.data.inputInviteCode === this.data.inviteCode) {
      wx.showToast({ title: '不能与自己配对', icon: 'none' });
      return;
    }

    wx.showLoading({ title: '配对中...' });

    try {
      await bindPartner(this.data.inputInviteCode);
      wx.showToast({
        title: '配对成功',
        icon: 'success'
      });
      
      // 刷新用户信息
      await getApp().getUserProfile();
      setTimeout(() => {
        wx.navigateBack();
      }, 1500);
    } catch (err) {
      wx.showToast({
        title: err.message || '配对失败',
        icon: 'none'
      });
    } finally {
      wx.hideLoading();
    }
  },

  async unbindPartner() {
    const confirm = await wx.showModal({
      title: '确认解除',
      content: '确定要解除配对吗？'
    });

    if (!confirm.confirm) return;

    wx.showLoading({ title: '处理中...' });
    
    try {
      await request({
        url: '/auth/unbind-partner/',
        method: 'POST'
      });
      
      wx.showToast({ title: '已解除', icon: 'success' });
      
      // 刷新用户信息
      await getApp().getUserProfile();
      setTimeout(() => {
        wx.navigateBack();
      }, 1500);
    } catch (err) {
      wx.showToast({ title: '操作失败', icon: 'none' });
    } finally {
      wx.hideLoading();
    }
  }
});
