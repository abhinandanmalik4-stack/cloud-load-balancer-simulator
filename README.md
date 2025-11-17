# Cloud Load Balancer Simulator

A Python-based GUI application that simulates **cloud resource management**, **task allocation**, and **load balancing** using Tkinter.

This project allows users to create servers, add tasks, and assign workloads intelligently based on capacity. It visually displays server utilization using progress bars and logs all operations in real time.  

Perfect for cloud computing students, beginners, and developers learning about **resource allocation**, **capacity planning**, and **load balancing concepts**.

---

## 🚀 Features

### 🖥️ **Server Management**
- Add new servers with custom capacity  
- Remove servers dynamically  
- Reset loads of all servers  
- Real-time server utilization with progress bars  

### 📦 **Task Management**
- Add tasks with custom load  
- Remove tasks  
- Assign or unassign tasks  
- Smart assignment: chooses the best server with available load  

### ⚙️ **Load Balancing Logic**
- Automatically picks the server with minimum load  
- Ensures server capacity is not exceeded  
- Supports:
  - Assign selected task  
  - Assign all tasks  
  - Unassign selected task  
  - Unassign all tasks  

### 📊 **Live Visualization**
- Each server has a live progress bar  
- Loads displayed as `current_load / capacity`  
- Assignments shown in the task list  

### 📝 **Logging**
- Shows every operation:
  - Added server  
  - Assigned task  
  - Failed assignment  
  - Removed task  
  - Reset loads  
- Clear log option available

---

## 🛠️ Technologies Used

- **Python 3**
- **Tkinter (GUI Framework)**
- **ttk ProgressBars**
- **simpledialog & messagebox** for input dialogs

---

## 📂 Project Structure

