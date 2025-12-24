// API接口常量
export const API = {
  // 用户相关
  LOGIN: '/auth/login/',
  USER_PROFILE: '/auth/profile/',
  BIND_PARTNER: '/auth/bind-partner/',
  UNBIND_PARTNER: '/auth/unbind-partner/',
  
  // 菜品相关
  DISHES: '/dishes/',
  DISH_UPLOAD: '/dishes/upload/',
  CATEGORIES: '/dishes/categories/',
  
  // 购物车
  CART: '/cart/',
  CART_ADD: '/cart/add/',
  CART_CLEAR: '/cart/clear/',
  
  // 订单
  ORDERS: '/orders/',
  ORDER_CREATE: '/orders/create/',
  ORDER_COMPLETE: (id) => `/orders/${id}/complete/`,
  
  // 备忘录
  MEMOS: '/memos/',
  MEMO_CREATE: '/memos/create/',
  MEMO_COMPLETE: (id) => `/memos/${id}/complete/`,
  MEMO_SUBSCRIBE: '/memos/subscribe/',
  MEMO_CATEGORIES: '/memos/categories/'
};

// 微信订阅消息模板ID（需要在微信后台申请）
export const TEMPLATE_IDS = {
  MEMO_REMINDER: 'your-memo-reminder-template-id'
};

// 缓存Key
export const STORAGE_KEYS = {
  TOKEN: 'token',
  USER_INFO: 'user_info'
};
