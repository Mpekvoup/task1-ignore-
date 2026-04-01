function getMax(arr) {
    if (!Array.isArray(arr) || arr.length === 0) return undefined;
    return arr.reduce((max, v) => (v > max ? v : max), arr[0]);
  }