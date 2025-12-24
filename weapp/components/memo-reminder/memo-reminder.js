Component({
  properties: {
    memoId: {
      type: Number,
      value: 0
    },
    reminderTime: {
      type: String,
      value: ''
    },
    enabled: {
      type: Boolean,
      value: false
    }
  },

  data: {
    localEnabled: false,
    localTime: ''
  },

  lifetimes: {
    attached() {
      this.setData({
        localEnabled: this.data.enabled,
        localTime: this.data.reminderTime
      });
    }
  },

  methods: {
    onToggleReminder(e) {
      const enabled = e.detail.value;
      this.setData({ localEnabled: enabled });
      this.triggerEvent('change', { enabled, time: this.data.localTime });
    },

    onTimeChange(e) {
      const time = e.detail.value;
      this.setData({ localTime: time });
      this.triggerEvent('change', { enabled: this.data.localEnabled, time });
    }
  }
});
