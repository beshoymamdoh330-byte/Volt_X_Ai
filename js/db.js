// db.js - Mock Database using LocalStorage for Volt x AI

const defaultData = {
  user: {
    points: 1250,
    currentConsumption: 345,
    budget: 500,
    spent: 345
  },
  devices: [
    { id: 'd1', name: 'تكييف الصالة', room: 'الصالة', power: 1.2, isOn: true, icon: 'fa-snowflake' },
    { id: 'd2', name: 'تلفزيون', room: 'غرفة المعيشة', power: 0.15, isOn: true, icon: 'fa-tv' },
    { id: 'd3', name: 'ثلاجة المطبخ', room: 'المطبخ', power: 0.3, isOn: true, icon: 'fa-icicles' },
    { id: 'd4', name: 'سخان الحمام', room: 'الحمام', power: 2.0, isOn: false, icon: 'fa-fire' },
    { id: 'd5', name: 'إضاءة الغرفة', room: 'غرفة النوم', power: 0.05, isOn: false, icon: 'fa-lightbulb' }
  ],
  bills: [
    { id: 'b1', month: 'أبريل 2025', amount: 450, status: 'unpaid', dueDate: '15 مايو 2025', kwh: 412 },
    { id: 'b2', month: 'مارس 2025', amount: 380, status: 'paid', dueDate: '15 أبريل 2025', kwh: 345 },
    { id: 'b3', month: 'فبراير 2025', amount: 290, status: 'paid', dueDate: '15 مارس 2025', kwh: 280 }
  ],
  messages: [
    { id: 'm1', title: 'تنبيه ذروة', body: 'يُرجى تقليل الاستهلاك لتجنب غرامات أوقات الذروة.', date: new Date().toISOString(), type: 'warning', read: false }
  ],
  medicalRequests: [],
  fraudCases: [
    { id: "FRD-992", user: "محطة وقود النور", type: "تلاعب في العداد", risk: "critical", location: "المنطقة الصناعية، 6 أكتوبر", estimatedLoss: "450,000", probability: 98, status: "pending" },
    { id: "FRD-991", user: "مخبز آلي", type: "استهلاك ليلي غير مبرر", risk: "high", location: "وسط البلد، القاهرة", estimatedLoss: "120,000", probability: 92, status: "pending" }
  ]
};

class VoltDB {
  constructor() {
    this.init();
  }

  init() {
    if (!localStorage.getItem('volt_db_initialized_v2')) {
      localStorage.setItem('volt_db', JSON.stringify(defaultData));
      localStorage.setItem('volt_db_initialized_v2', 'true');
    }
  }

  getData() {
    return JSON.parse(localStorage.getItem('volt_db'));
  }

  saveData(data) {
    localStorage.setItem('volt_db', JSON.stringify(data));
  }

  // --- Devices ---
  getDevices() { return this.getData().devices; }
  addDevice(device) {
    const data = this.getData();
    device.id = 'd' + Date.now();
    data.devices.push(device);
    this.saveData(data);
  }
  toggleDevice(id) {
    const data = this.getData();
    const device = data.devices.find(d => d.id === id);
    if(device) device.isOn = !device.isOn;
    this.saveData(data);
  }
  deleteDevice(id) {
    const data = this.getData();
    data.devices = data.devices.filter(d => d.id !== id);
    this.saveData(data);
  }

  // --- Bills ---
  getBills() { return this.getData().bills; }
  payBill(id) {
    const data = this.getData();
    const bill = data.bills.find(b => b.id === id);
    if(bill) bill.status = 'paid';
    data.user.points += 50; // reward for paying
    this.saveData(data);
  }

  // --- Messages ---
  getMessages() { return this.getData().messages; }
  addMessage(msg) {
    const data = this.getData();
    msg.id = 'm' + Date.now();
    msg.date = new Date().toISOString();
    msg.read = false;
    data.messages.unshift(msg);
    this.saveData(data);
  }
  markMessagesRead() {
    const data = this.getData();
    data.messages.forEach(m => m.read = true);
    this.saveData(data);
  }

  // --- User ---
  getUser() { return this.getData().user; }
}

const db = new VoltDB();
window.db = db; // Export to global scope
