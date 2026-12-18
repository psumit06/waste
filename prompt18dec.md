# Task: Modify Postman-to-JMeter Agent Harness – Preserve Synthetic Client Secrets in Validation JMX

I want you to analyse and modify the existing Postman Collection-to-JMeter script generation workflow.

## 1. Current behaviour

Currently, when the agent processes a Postman collection, it identifies sensitive fields such as `client_secret` and replaces their actual values with external JMeter properties.

For example:

**Input Postman request:**
```json
{
  "key": "client_secret",
  "value": "synthetic_secret_12345"
}
```

**Current generated JMeter value:**
```text
${__P(client_secret)}
```

This creates a problem during JMeter script validation and self-healing because the validation execution does not necessarily receive the external property. Authentication therefore fails even though the original Postman request contains the correct synthetic lower-environment value.

## 2. Required behaviour

Implement a validation-specific secret-handling mechanism.

When generating a JMeter validation script:

- Preserve the original synthetic client-secret value from the Postman collection.
- Do not replace that value with `${__P(client_secret)}`.
- Ensure the generated validation JMX contains the original value.
- Ensure JMeter validation can execute without requiring the user to supply that particular synthetic secret externally.
- Preserve the value during self-healing and subsequent JMX regeneration.

For the final JMeter script intended for normal deployment or distribution, retain the existing behaviour of externalizing secrets into JMeter properties.

## 3. Important implementation requirements

1. First inspect the existing architecture and identify the exact components responsible for:
   - Postman collection parsing.
   - Secret detection.
   - Secret/property substitution.
   - JMX generation.
   - JMeter validation execution.
   - Self-healing and JMX regeneration.

2. Understand how the existing generation mode is determined.

3. Introduce a separate configuration or execution context for validation mode.

4. Apply the inline synthetic-secret behaviour only when generating validation JMX.

5. Do not globally disable secret detection or secret externalization.

6. Do not modify unrelated correlation, extraction, authentication, assertion, or request-generation logic.

7. Ensure the self-healing process preserves the validation-specific secret-handling policy throughout its lifecycle.

8. Never inline credentials classified as production or real credentials. The inline behaviour must be explicitly enabled for approved synthetic lower-environment test credentials only.

9. Do not expose secret values in application logs, debugging output, or error messages.

## 4. Backward compatibility

The existing functionality must remain unchanged for:

- Normal JMeter script generation.
- External JMeter property substitution.
- Production-ready JMX generation.
- Existing Postman collection parsing.
- Correlation and dynamic parameter handling.
- Self-healing functionality other than the required validation-specific adjustment.

If validation mode is not explicitly enabled, retain the existing secret-externalization behaviour.

## 5. Testing requirements

Create or update tests to verify:

**Test A – Validation mode**
- Input contains a synthetic client_secret.
- Generated validation JMX contains the original value.
- The value is not replaced by `${__P(client_secret)}`.

**Test B – Normal generation mode**
- Input contains the same synthetic client_secret.
- Generated normal JMX uses `${__P(client_secret)}`.

**Test C – Self-healing**
- Generate a validation JMX.
- Simulate a validation failure.
- Trigger self-healing and regenerate the JMX.
- Verify the original synthetic client_secret remains intact.

**Test D – Backward compatibility**
- Existing test cases continue passing.
- Other secrets and dynamic parameters retain their existing behaviour.

**Test E – Security**
- Verify real or production credentials cannot be inlined through the validation option.
- Verify secrets are not printed in logs.

## 6. Implementation approach

Before changing code:

1. Map the existing execution flow.
2. Identify the smallest possible set of files requiring modification.
3. Explain the proposed changes.
4. Implement the changes without unnecessarily refactoring the existing architecture.
5. Run the relevant unit and integration tests.

Do not assume where secret substitution occurs. Trace the actual implementation first.

## 7. Expected deliverables

Provide:

- Files modified.
- Explanation of the existing versus new behaviour.
- Description of the validation-specific configuration.
- Before-and-after JMX examples.
- Unit test results.
- Any remaining limitations or security considerations.

The objective is to make validation JMX independently executable using approved synthetic lower-environment credentials, without compromising the existing security model of the final JMeter scripts.
