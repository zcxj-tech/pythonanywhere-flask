<script setup>
import { ref, onMounted } from 'vue';

// 状态管理
const systemInfo = ref(null);
const users = ref([]);
const newUsername = ref('');
const newPassword = ref('');
const loading = ref(false);

// 测试系统信息和时间戳
async function testSystemInfo() {
  loading.value = true;
  try {
    const response = await fetch('/api/system-info');
    systemInfo.value = await response.json();
  } catch (error) {
    console.error('Error fetching system info:', error);
  } finally {
    loading.value = false;
  }
}

// 获取所有用户
async function fetchUsers() {
  try {
    const response = await fetch('/api/users');
    const data = await response.json();
    if (data.status === 'success') {
      users.value = data.users;
    }
  } catch (error) {
    console.error('Error fetching users:', error);
  }
}

// 添加用户
async function addUser() {
  if (!newUsername.value || !newPassword.value) return;
  
  try {
    const response = await fetch('/api/users', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({ username: newUsername.value, password: newPassword.value })
    });
    
    if (response.ok) {
      await fetchUsers();
      newUsername.value = '';
      newPassword.value = '';
    } else {
      const error = await response.json();
      alert(error.message);
    }
  } catch (error) {
    console.error('Error adding user:', error);
  }
}

// 删除用户
async function deleteUser(userId) {
  try {
    const response = await fetch(`/api/users/${userId}`, {
      method: 'DELETE'
    });
    
    if (response.ok) {
      await fetchUsers();
    } else {
      const error = await response.json();
      alert(error.message);
    }
  } catch (error) {
    console.error('Error deleting user:', error);
  }
}

// 初始化
onMounted(() => {
  fetchUsers();
});
</script>

<template>
  <div class="container">
    <h1>Flask + Vue 前后端分离项目</h1>
    
    <!-- 测试系统信息和时间戳 -->
    <section class="section">
      <h2>测试后端接口</h2>
      <button @click="testSystemInfo" :disabled="loading">
        {{ loading ? '测试中...' : '测试系统信息和时间戳' }}
      </button>
      <div v-if="systemInfo" class="result">
        <h3>系统信息:</h3>
        <p>系统: {{ systemInfo.system }}</p>
        <p>系统版本: {{ systemInfo.system_version }}</p>
        <p>Python版本: {{ systemInfo.python_version }}</p>
        <p>运行时长: {{ systemInfo.uptime_seconds }}秒</p>
        <p>时间戳: {{ systemInfo.timestamp }}</p>
        <p>当前时间: {{ new Date(systemInfo.timestamp * 1000).toLocaleString() }}</p>
      </div>
    </section>
    
    <!-- 用户管理功能 -->
    <section class="section">
      <h2>用户管理</h2>
      
      <!-- 添加用户 -->
      <div class="add-user">
        <input
          v-model="newUsername"
          type="text"
          placeholder="输入用户名"
          required
        />
        <input
          v-model="newPassword"
          type="password"
          placeholder="输入密码"
          required
        />
        <button @click="addUser">添加用户</button>
      </div>
      
      <!-- 用户列表 -->
      <div class="users-list">
        <div class="users-header">
          <h3>用户列表</h3>
          <button @click="fetchUsers">刷新用户</button>
        </div>
        <table v-if="users.length > 0">
          <thead>
            <tr>
              <th>ID</th>
              <th>用户名</th>
              <th>密码</th>
              <th>操作</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="user in users" :key="user.id">
              <td>{{ user.id }}</td>
              <td>{{ user.username }}</td>
              <td>{{ user.password }}</td>
              <td>
                <button @click="deleteUser(user.id)">删除</button>
              </td>
            </tr>
          </tbody>
        </table>
        <p v-else>暂无用户</p>
      </div>
    </section>
  </div>
</template>

<style scoped>
.container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 20px;
}

.section {
  margin-bottom: 40px;
  padding: 20px;
  border: 1px solid #ddd;
  border-radius: 8px;
}

h1, h2, h3 {
  color: #333;
}

button {
  padding: 8px 16px;
  background-color: #4CAF50;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  margin-right: 10px;
}

button:hover {
  background-color: #45a049;
}

button:disabled {
  background-color: #cccccc;
  cursor: not-allowed;
}

.result {
  margin-top: 20px;
  padding: 15px;
  background-color: #f0f8ff;
  border-radius: 4px;
}

.add-user {
  margin-bottom: 30px;
  padding: 20px;
  background-color: #f5f5f5;
  border-radius: 8px;
}

.add-user input {
  padding: 10px;
  margin-right: 15px;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 14px;
}

.users-list {
  margin-bottom: 30px;
}

.users-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.users-header h3 {
  margin: 0;
}

.users-list table {
  width: 100%;
  border-collapse: collapse;
  background-color: #f5f5f5;
  border-radius: 8px;
  overflow: hidden;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.users-list th {
  padding: 12px 15px;
  text-align: center;
  border-bottom: 1px solid #eee;
  background-color: #e9e9e9;
  font-weight: 600;
  color: #333;
}

.users-list td {
  padding: 12px 15px;
  text-align: center;
  border-bottom: 1px solid #eee;
}

.users-list tr:hover {
  background-color: #f0f0f0;
}

.users-list tr:last-child td {
  border-bottom: none;
}

.users-list td button {
  padding: 6px 12px;
  font-size: 14px;
}
</style>
