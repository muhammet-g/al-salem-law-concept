// وحّد الأرقام العربية والفارسية للتحقق من الصيغة دون تغيير قيمة الحقل.
// Normalize Arabic and Persian digits for format checks without changing the field value.
const normalizeDigits = (value) => value.replace(/[٠-٩۰-۹]/g, (digit) => {
  const code = digit.codePointAt(0);
  return String(code - (code >= 0x6f0 ? 0x6f0 : 0x660));
});

// أعد معرف الرسالة المترجمة أو null؛ التحقق من الصيغة لا يثبت الهوية أو ملكية البريد.
// Return a localized message key or null; format validation does not verify identity or email ownership.
export function validateField(key, control, serviceKeys) {
  const value = control.value.trim();
  if (key === 'name') {
    if (!value) return 'error.name.required';
    if (Array.from(value).length < 2 || Array.from(value).length > 100) return 'error.name.invalid';
  }
  if (key === 'phone') {
    if (!value) return 'error.phone.required';
    const normalized = normalizeDigits(value);
    const count = normalized.replace(/\D/g, '').length;
    if (!/^\+?[\d\s()-]+$/.test(normalized) || count < 7 || count > 15) return 'error.phone.invalid';
  }
  if (key === 'email' && value && (value.length > 254 || !/^[^\s@]+@[^\s@.]+(?:\.[^\s@.]+)+$/.test(value))) return 'error.email.invalid';
  if (key === 'service' && !serviceKeys.has(value)) return 'error.service.required';
  if (key === 'summary' && Array.from(control.value).length > 600) return 'error.summary.long';
  if (key === 'consent' && !control.checked) return 'error.consent.required';
  return null;
}
