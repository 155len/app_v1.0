Page({
  data: {
    windowHeight: 0, // 屏幕高度（适配scroll-view）
    categoryList: [], // 全部分类
    activeCategory: 0, // 当前选中分类ID
    activeCategoryName: "", // 当前选中分类名称
    currentGoodsList: [] // 当前分类下的商品
  },

  onLoad() {
    // 获取屏幕高度（适配scroll-view高度）
    const systemInfo = wx.getSystemInfoSync();
    this.setData({ windowHeight: systemInfo.windowHeight });

    // 模拟分类和商品数据（实际项目替换为接口请求）
    this.initData();
  },

  // 初始化分类和商品数据
  initData() {
    // 分类列表（示例）
    const categoryList = [
      { id: 1, name: "热销榜" },
      { id: 2, name: "主食" },
      { id: 3, name: "饮品" },
      { id: 4, name: "小吃" },
      { id: 5, name: "甜品" }
    ];

    // 商品列表（示例，image路径对应nginx代理地址）
    const goodsList = [
      { id: 101, name: "经典牛肉饭", price: 28.8, image: "/media/dishes/Jdd4qq6tr5Ac15ff60512c62b35f08a6cc0db4e211c8.png", categoryId: 1 },
      { id: 102, name: "冰镇可乐", price: 3.5, image: "/media/dishes/drink_cola.png", categoryId: 3 },
      { id: 103, name: "黄金炸薯条", price: 8.9, image: "/media/dishes/snack_fries.png", categoryId: 4 },
      { id: 104, name: "番茄鸡蛋面", price: 15.8, image: "/media/dishes/noodle_tomato.png", categoryId: 2 },
      { id: 105, name: "芒果布丁", price: 9.9, image: "/media/dishes/dessert_pudding.png", categoryId: 5 }
    ];

    // 默认选中第一个分类
    const defaultCategory = categoryList[0];
    this.setData({
      categoryList,
      activeCategory: defaultCategory.id,
      activeCategoryName: defaultCategory.name,
      // 筛选默认分类下的商品
      currentGoodsList: goodsList.filter(item => item.categoryId === defaultCategory.id)
    });
  },

  // 切换分类
  switchCategory(e) {
    const categoryId = e.currentTarget.dataset.id;
    const categoryItem = this.data.categoryList.find(item => item.id === categoryId);

    // 模拟商品筛选（实际替换为接口请求）
    const goodsList = [
      { id: 101, name: "经典牛肉饭", price: 28.8, image: "/media/dishes/Jdd4qq6tr5Ac15ff60512c62b35f08a6cc0db4e211c8.png", categoryId: 1 },
      { id: 102, name: "冰镇可乐", price: 3.5, image: "/media/dishes/drink_cola.png", categoryId: 3 },
      { id: 103, name: "黄金炸薯条", price: 8.9, image: "/media/dishes/snack_fries.png", categoryId: 4 },
      { id: 104, name: "番茄鸡蛋面", price: 15.8, image: "/media/dishes/noodle_tomato.png", categoryId: 2 },
      { id: 105, name: "芒果布丁", price: 9.9, image: "/media/dishes/dessert_pudding.png", categoryId: 5 }
    ];

    this.setData({
      activeCategory: categoryId,
      activeCategoryName: categoryItem.name,
      currentGoodsList: goodsList.filter(item => item.categoryId === categoryId)
    });
  },

  // 加入购物车（示例）
  addCart() {
    wx.showToast({ title: "加入购物车成功", icon: "success" });
  },

  // 下拉刷新
  onPullDownRefresh() {
    this.initData();
    wx.stopPullDownRefresh();
  }
});
