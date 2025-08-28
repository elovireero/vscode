const form = document.getElementById('loginForm');
const errorMsg = document.getElementById('errorMsg');

function validatePassword(password) {
  const regex = /^(?=.*[A-Z])[A-Za-z\d@$!%*?#&]{6,}$/;
  return regex.test(password);
}

form.addEventListener('submit', function(e) {
  e.preventDefault();
  const password = document.getElementById('password').value;

  if (!validatePassword(password)) {
    errorMsg.textContent = 'Password must be at least 6 characters and include at least one uppercase letter.';
  } else {
    errorMsg.textContent = '';
    alert('Logged in successfully (demo purpose)');
  }
});
