const test = require("node:test");
const assert = require("node:assert/strict");

const {
  getRequiredDocuments,
  getSettlementDeadline,
  getTravelSummary,
  policyData,
} = require("../src/policy-data.js");

test("domestic lookup returns lodging and daily allowance for manager grade", () => {
  const summary = getTravelSummary("domestic", "과장");

  assert.equal(summary.typeLabel, "국내출장");
  assert.equal(summary.grade, "과장");
  assert.equal(summary.lodging.primary.label, "서울·수도권");
  assert.equal(summary.lodging.primary.amount, "120,000원");
  assert.equal(summary.lodging.secondary.amount, "100,000원");
  assert.equal(summary.dailyAllowance.fullDay, "25,000원");
  assert.equal(summary.dailyAllowance.shortTrip, "12,500원");
});

test("overseas lookup returns flight, lodging, and daily allowance for director grade", () => {
  const summary = getTravelSummary("overseas", "부장");

  assert.equal(summary.typeLabel, "해외출장");
  assert.equal(summary.grade, "부장");
  assert.equal(summary.flight.shortHaul, "이코노미");
  assert.equal(summary.flight.longHaul, "비즈니스클래스");
  assert.equal(summary.lodging.primary.amount, "USD 200 / EUR 180");
  assert.equal(summary.dailyAllowance.fullDay, "$80");
});

test("required documents differ by travel type", () => {
  assert.deepEqual(getRequiredDocuments("domestic"), [
    "출장정산서",
    "교통비영수증",
    "숙박영수증(해당시)",
    "기타비용영수증(해당시)",
    "출장결과보고서(선택)",
  ]);

  assert.deepEqual(getRequiredDocuments("overseas"), [
    "출장정산서",
    "교통비영수증",
    "숙박영수증",
    "기타비용영수증(해당시)",
    "출장결과보고서",
  ]);
});

test("settlement deadlines match domestic and overseas policy", () => {
  assert.equal(getSettlementDeadline("domestic"), "출장복귀 후 5근무일 이내");
  assert.equal(getSettlementDeadline("overseas"), "귀국 후 7근무일 이내");
});

test("policy metadata identifies the source document version", () => {
  assert.equal(policyData.metadata.documentNumber, "LIG-DNA-HR-2025-003");
  assert.equal(policyData.metadata.version, "v3.2");
  assert.equal(policyData.metadata.effectiveDate, "2025년 4월 1일");
});
