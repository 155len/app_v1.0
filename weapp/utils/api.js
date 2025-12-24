import { API } from './constants';

const app = getApp();

// 统一请求封装
export const request = async (options) => {
  return app.request(options);
};

// 用户相关
export const login = async (code, userInfo) => {
  return request({
    url: API.LOGIN,
    method: 'POST',
    data: {
      code,
      nickname: userInfo.nickName,
      avatar_url: userInfo.avatarUrl
    }
  });
};

export const getUserProfile = async () => {
  return request({
    url: API.USER_PROFILE,
    method: 'GET'
  });
};

export const bindPartner = async (inviteCode) => {
  return request({
    url: API.BIND_PARTNER,
    method: 'POST',
    data: { invite_code: inviteCode }
  });
};

// 菜品相关
export const getDishes = async (params = {}) => {
  return request({
    url: API.DISHES,
    method: 'GET',
    data: params
  });
};

export const uploadDish = async (data) => {
  return request({
    url: API.DISH_UPLOAD,
    method: 'POST',
    data: data
  });
};

// 购物车
export const getCartList = async () => {
  return request({
    url: API.CART,
    method: 'GET'
  });
};

export const addToCart = async (dishId, quantity = 1, note = '') => {
  return request({
    url: API.CART_ADD,
    method: 'POST',
    data: {
      dish: dishId,
      quantity,
      note
    }
  });
};

export const updateCart = async (cartId, quantity) => {
  return request({
    url: `${API.CART}${cartId}/`,
    method: 'PUT',
    data: { quantity }
  });
};

export const deleteCart = async (cartId) => {
  return request({
    url: `${API.CART}${cartId}/delete/`,
    method: 'DELETE'
  });
};

export const clearCart = async () => {
  return request({
    url: API.CART_CLEAR,
    method: 'POST'
  });
};

// 订单
export const createOrder = async (cartIds) => {
  return request({
    url: API.ORDER_CREATE,
    method: 'POST',
    data: { cart_ids: cartIds }
  });
};

export const getOrders = async () => {
  return request({
    url: API.ORDERS,
    method: 'GET'
  });
};

export const completeOrder = async (orderId) => {
  return request({
    url: API.ORDER_COMPLETE(orderId),
    method: 'PUT'
  });
};

// 备忘录
export const getMemos = async (params = {}) => {
  return request({
    url: API.MEMOS,
    method: 'GET',
    data: params
  });
};

export const createMemo = async (data) => {
  return request({
    url: API.MEMO_CREATE,
    method: 'POST',
    data: data
  });
};

export const updateMemo = async (id, data) => {
  return request({
    url: `${API.MEMOS}${id}/`,
    method: 'PUT',
    data: data
  });
};

export const deleteMemo = async (id) => {
  return request({
    url: `${API.MEMOS}${id}/delete/`,
    method: 'DELETE'
  });
};

export const completeMemo = async (id, isCompleted) => {
  return request({
    url: API.MEMO_COMPLETE(id),
    method: 'PUT',
    data: { is_completed: isCompleted }
  });
};

export const subscribeReminder = async (memoId, templateId) => {
  return request({
    url: API.MEMO_SUBSCRIBE,
    method: 'POST',
    data: {
      memo_id: memoId,
      template_id: templateId
    }
  });
};
