import { createMemo, updateMemo, getMemos, subscribeReminder } from '../../utils/api';
import { TEMPLATE_IDS } from '../../utils/constants';

Page({
  data: {
    isEdit: false,
    memoId: null,
    categories: [
      { value: 'shopping', label: '采购清单' },
      { value: 'restaurant', label: '餐厅备忘' },
      { value: 'travel', label: '出行物品' },
      { value: 'other', label: '其他' }
    ],
    categoryIndex: 0,
    priorities: [
      { value: 'low', label: '低优先级' },
      { value: 'medium', label: '中优先级' },
      { value: 'high', label: '高优先级' }
    ],
    formData: {
      content: '',
      category: 'shopping',
      priority: 'medium',
      reminder_time: ''
    },
    isSubscribed: false
  },

  onLoad(options) {
    if (options.id) {
      // 编辑模式
      this.setData({
        isEdit: true,
        memoId: options.id
      });
      this.loadMemo(options.id);
    }
  },

  async loadMemo(id) {
    try {
      const res = await getMemos({ id });
      const memo = res[0] || res.results?.[0];
      if (memo) {
        const categoryIndex = this.data.categories.findIndex(c => c.value === memo.category);
        this.setData({
          formData: {
            content: memo.content,
            category: memo.category,
            priority: memo.priority,
            reminder_time: memo.reminder_time || ''
          },
          categoryIndex: categoryIndex >= 0 ? categoryIndex : 0
        });
      }
    } catch (err) {
      wx.showToast({ title: '加载失败', icon: 'none' });
    }
  },

  changeCategory(e) {
    const index = e.detail.value;
    this.setData({
      categoryIndex: index,
      'formData.category': this.data.categories[index].value
    });
  },

  changePriority(e) {
    this.setData({
      'formData.priority': e.detail.value
    });
  },

  changeReminderTime(e) {
    this.setData({
      'formData.reminder_time': e.detail.value
    });
  },

  // 订阅提醒
  async subscribeReminder() {
    try {
      // 申请订阅消息权限
      const res = await wx.requestSubscribeMessage({
        tmplIds: [TEMPLATE_IDS.MEMO_REMINDER]
      });

      if (res[TEMPLATE_IDS.MEMO_REMINDER] === 'accept') {
        this.setData({ isSubscribed: true });
        wx.showToast({ title: '订阅成功', icon: 'success' });
      } else {
        wx.showToast({ title: '请开启订阅通知', icon: 'none' });
      }
    } catch (err) {
      wx.showToast({ title: '订阅失败', icon: 'none' });
    }
  },

  // 保存备忘
  async saveMemo(e) {
    const formData = e.detail.value;
    
    // 验证必填
    if (!formData.content.trim()) {
      wx.showToast({ title: '请输入内容', icon: 'none' });
      return;
    }

    wx.showLoading({ title: '保存中...' });

    try {
      let res;
      if (this.data.isEdit) {
        res = await updateMemo(this.data.memoId, formData);
      } else {
        res = await createMemo(formData);
        
        // 如果有设置提醒时间且已订阅，注册提醒
        if (formData.reminder_time && this.data.isSubscribed) {
          try {
            await subscribeReminder(res.id, TEMPLATE_IDS.MEMO_REMINDER);
          } catch (err) {
            console.error('提醒注册失败:', err);
          }
        }
      }

      wx.showToast({
        title: '保存成功',
        icon: 'success'
      });

      setTimeout(() => {
        wx.navigateBack();
      }, 1500);
    } catch (err) {
      wx.showToast({
        title: '保存失败',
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
