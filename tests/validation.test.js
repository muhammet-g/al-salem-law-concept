import test from 'node:test';
import assert from 'node:assert/strict';
import { validateField } from '../src/lib/validation.js';

const services = new Set(['corporate', 'contracts', 'disputes', 'employment', 'real-estate', 'advice']);
const validate = (key, value = '', checked = false) => validateField(key, { value, checked }, services);

test('names support Unicode and enforce trimmed length', () => {
  assert.equal(validate('name', '  '), 'error.name.required');
  assert.equal(validate('name', 'س'), 'error.name.invalid');
  assert.equal(validate('name', 'عينة تجريبية'), null);
  assert.equal(validate('name', 'A'.repeat(101)), 'error.name.invalid');
});
test('phone normalization accepts Arabic and Persian numerals without asserting identity', () => {
  for (const value of ['0000000000', '+٠٠٠ ٠٠٠ ٠٠٠٠', '+۰۰۰ (۰۰۰) ۰۰۰۰']) assert.equal(validate('phone', value), null);
  for (const value of ['000', '0000000000000000', '000ABC0000', '++0000000000', '000+0000000']) assert.equal(validate('phone', value), 'error.phone.invalid');
  assert.equal(validate('phone'), 'error.phone.required');
});
test('email is optional and format validation never verifies ownership', () => {
  assert.equal(validate('email'), null);
  assert.equal(validate('email', 'name@example.com'), null);
  for (const value of ['name@', 'name@@example.com', 'name@a..b', 'name example@a.b']) assert.equal(validate('email', value), 'error.email.invalid');
});
test('service is restricted to the six approved values', () => {
  for (const key of services) assert.equal(validate('service', key), null);
  assert.equal(validate('service', 'unknown'), 'error.service.required');
  assert.equal(validate('service'), 'error.service.required');
});
test('summary is optional and limited to 600 Unicode code points', () => {
  assert.equal(validate('summary'), null);
  assert.equal(validate('summary', 'س'.repeat(600)), null);
  assert.equal(validate('summary', 'س'.repeat(601)), 'error.summary.long');
});
test('privacy consent always requires an explicit checked state', () => {
  assert.equal(validate('consent'), 'error.consent.required');
  assert.equal(validate('consent', '', true), null);
});
