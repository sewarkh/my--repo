import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
  stages: [
    { duration: '30s', target: 5 },
    { duration: '60s', target: 20 },
    { duration: '30s', target: 40 },
    { duration: '30s', target: 0 },
  ],
  thresholds: {
    http_req_failed: ['rate<0.05'],
    http_req_duration: ['p(95)<1000'],
  },
};

const payload = JSON.stringify({
  tenure_months: 8,
  monthly_charges: 95.5,
  contract: 'month-to-month',
  internet_service: 'fiber',
  support_calls: 4,
});
const params = { headers: { 'Content-Type': 'application/json' } };

export default function () {
  const response = http.post(`${__ENV.BASE_URL || 'http://127.0.0.1:8000'}/predict`, payload, params);
  check(response, { 'prediction returned HTTP 200': (r) => r.status === 200 });
  sleep(0.2);
}
