Component({
  properties: {
    dish: {
      type: Object,
      value: {}
    }
  },

  methods: {
    onAddToCart() {
      this.triggerEvent('add-to-cart', {
        dishId: this.data.dish.id
      });
    }
  }
});
