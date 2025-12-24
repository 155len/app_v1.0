import { uploadDish } from '../../utils/api';

Page({
  data: {
    tempImagePath: '',
    formData: {
      name: '',
      price: '',
      category: 'chinese'
    },
    categories: [
      { value: 'chinese', label: '中餐' },
      { value: 'western', label: '西餐' },
      { value: 'drink', label: '饮品' },
      { value: 'snack', label: '小吃' },
      { value: 'dessert', label: '甜品' },
      { value: 'other', label: '其他' }
    ],
    categoryIndex: 0
  },

  // 选择图片
  chooseImage() {
    wx.chooseMedia({
      count: 1,
      mediaType: ['image'],
      sourceType: ['album', 'camera'],
      success: (res) => {
        this.setData({
          tempImagePath: res.tempFiles[0].tempFilePath
        });
      }
    });
  },

  changeCategory(e) {
    const index = e.detail.value;
    this.setData({
      categoryIndex: index,
      'formData.category': this.data.categories[index].value
    });
  },

  // 上传菜品
  async uploadDish(e) {
    const formData = e.detail.value;
    
    // 验证必填
    if (!formData.name || !formData.price || !this.data.tempImagePath) {
      wx.showToast({ title: '请填写完整信息', icon: 'none' });
      return;
    }

    wx.showLoading({ title: '上传中...', mask: true });

    try {
      // 上传图片到后端（这里简化处理，实际可能需要先上传到云存储）
      const uploadRes = await wx.cloud.uploadFile({
        cloudPath: `dishes/${Date.now()}-${Math.random()}.png`,
        filePath: this.data.tempImagePath
      });

      // 提交菜品信息
      await uploadDish({
        name: formData.name,
        price: parseFloat(formData.price),
        category: formData.category,
        image: uploadRes.fileID
      });

      wx.showToast({
        title: '上传成功',
        icon: 'success'
      });

      setTimeout(() => {
        wx.navigateBack();
      }, 1500);
    } catch (err) {
      wx.showToast({
        title: '上传失败',
        icon: 'none'
      });
    } finally {
      wx.hideLoading();
    }
  },

  goBack() {
    wx.navigateBack();
  }
});
