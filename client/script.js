const API_URL = 'http://127.0.0.1:8000';
const createUserFormElement = document.getElementById('create-user-form');
createUserFormElement.setAttribute('action', `${API_URL}/create_user`);