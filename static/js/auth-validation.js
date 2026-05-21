document.addEventListener('DOMContentLoaded', function() {
    // Validate email.
    function validateEmail(email) {
        const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        return re.test(email);
    }

    // Show an error message.
    function showError(input, message) {
        const formControl = input.parentElement;
        const errorDiv = formControl.querySelector('.invalid-feedback') || document.createElement('div');
        errorDiv.className = 'invalid-feedback';
        errorDiv.textContent = message;
        if (!formControl.querySelector('.invalid-feedback')) {
            formControl.appendChild(errorDiv);
        }
        input.classList.add('is-invalid');
    }

    // Remove an error message.
    function removeError(input) {
        const formControl = input.parentElement;
        const errorDiv = formControl.querySelector('.invalid-feedback');
        if (errorDiv) {
            errorDiv.remove();
        }
        input.classList.remove('is-invalid');
    }

    // Email validation.
    const emailInput = document.getElementById('id_email') || document.getElementById('id_login');
    if (emailInput) {
        emailInput.addEventListener('blur', function() {
            if (!validateEmail(this.value)) {
                showError(this, 'Please enter a valid email address');
            } else {
                removeError(this);
            }
        });
    }

    // Password validation for registration pages.
    const password1 = document.getElementById('id_password1');
    const password2 = document.getElementById('id_password2');
    
    if (password1 && password2) {
        // Password strength validation.
        password1.addEventListener('input', function() {
            if (this.value.length < 8) {
                showError(this, 'Password must be at least 8 characters');
            } else {
                removeError(this);
            }
        });

        // Password confirmation validation.
        password2.addEventListener('input', function() {
            if (this.value !== password1.value) {
                showError(this, 'Passwords do not match');
            } else {
                removeError(this);
            }
        });
    }

    // --- Visual password rule validation ---
    function isCommonPassword(pw) {
        const common = ["123456", "password", "qwerty", "abc123", "letmein", "111111"];
        return common.includes(pw.toLowerCase());
    }
    const ruleLength = document.getElementById('rule-length');
    const ruleNumeric = document.getElementById('rule-numeric');
    const ruleCommon = document.getElementById('rule-common');
    const ruleSimilar = document.getElementById('rule-similar');
    function validatePasswordRules() {
        if (!password1) return;
        const pw = password1.value;
        const email = emailInput ? emailInput.value : '';
        // Rule: at least 8 characters.
        if (ruleLength) {
            if (pw.length >= 8) {
                ruleLength.classList.remove('text-danger');
                ruleLength.classList.add('text-success');
            } else {
                ruleLength.classList.add('text-danger');
                ruleLength.classList.remove('text-success');
            }
        }
        // Rule: cannot be entirely numeric.
        if (ruleNumeric) {
            if (!/^\d+$/.test(pw) || pw.length === 0) {
                ruleNumeric.classList.remove('text-danger');
                ruleNumeric.classList.add('text-success');
            } else {
                ruleNumeric.classList.add('text-danger');
                ruleNumeric.classList.remove('text-success');
            }
        }
        // Rule: cannot be a common password.
        if (ruleCommon) {
            if (!isCommonPassword(pw) || pw.length === 0) {
                ruleCommon.classList.remove('text-danger');
                ruleCommon.classList.add('text-success');
            } else {
                ruleCommon.classList.add('text-danger');
                ruleCommon.classList.remove('text-success');
            }
        }
        // Rule: cannot be similar to the email address.
        if (ruleSimilar) {
            if (email && pw && !pw.toLowerCase().includes(email.toLowerCase().split('@')[0])) {
                ruleSimilar.classList.remove('text-danger');
                ruleSimilar.classList.add('text-success');
            } else if (!email || !pw) {
                ruleSimilar.classList.add('text-danger');
                ruleSimilar.classList.remove('text-success');
            } else {
                ruleSimilar.classList.add('text-danger');
                ruleSimilar.classList.remove('text-success');
            }
        }
    }
    if (password1) {
        password1.addEventListener('input', validatePasswordRules);
    }
    if (emailInput) {
        emailInput.addEventListener('input', validatePasswordRules);
    }

    // Validate the form before submission.
    const form = document.querySelector('form');
    if (form) {
        form.addEventListener('submit', function(e) {
            let isValid = true;

            // Validate email.
            if (emailInput && !validateEmail(emailInput.value)) {
                showError(emailInput, 'Please enter a valid email address');
                isValid = false;
            }

            // Validate passwords on the registration page.
            if (password1 && password2) {
                if (password1.value.length < 8) {
                    showError(password1, 'Password must be at least 8 characters');
                    isValid = false;
                }
                if (password1.value !== password2.value) {
                    showError(password2, 'Passwords do not match');
                    isValid = false;
                }
            }

            if (!isValid) {
                e.preventDefault();
            }
        });
    }
}); 
