import { login as loginApi } from './api';

// 微信登录
export const wechatLogin = () => {
  return new Promise((resolve, reject) => {
    wx.login({
      success: async (res) => {
        if (res.code) {
          try {
            // 获取用户信息
            const userInfoRes = await wx.getUserProfile({
              desc: '用于完善用户资料'
            });
            
            // 调用后端登录
            const loginRes = await loginApi(res.code, userInfoRes.userInfo);
            
            resolve({
              token: loginRes.token,
              userInfo: loginRes.user,
              inviteCode: loginRes.invite_code
            });
          } catch (err) {
            reject(err);
          }
        } else {
          reject(new Error('登录失败'));
        }
      },
      fail: reject
    });
  });
};

// 检查登录状态
export const checkLogin = () => {
  const token = wx.getStorageSync('token');
  return !!token;
};

// 退出登录
export const logout = () => {
  const app = getApp();
  app.clearAuth();
  wx.reLaunch({
    url: '/pages/user/user'
  });
};
