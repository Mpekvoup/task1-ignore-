function validateField(name, value) {
  if (!value || value.trim() === "") {
    console.log(`Поле ${name} не может быть пустым`);
    return false;
  }
  return true;
}

const validateName = (name) => validateField("name", name);
const validateEmail = (email) => validateField("email", email);
const validateCity = (city) => validateField("city", city);