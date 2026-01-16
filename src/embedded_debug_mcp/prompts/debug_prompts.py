"""
Debug Prompts Module

This module implements MCP prompts for AI guidance.
"""

from .. import singleton


@singleton.mcp.prompt()
async def analyze_crash(logs: str, context: str = "") -> str:
    """
    Provide crash analysis guidance.
    
    Args:
        logs: Log data to analyze
        context: Additional context information
        
    Returns:
        Prompt template for crash analysis
    """
    return f"""# Crash Analysis Request

## Log Data
```
{logs}
```

## Context
{context if context else "No additional context provided."}

## Analysis Instructions

Please analyze the above crash logs and provide:

1. **Root Cause Identification**
   - Identify the primary error code(s) in the logs
   - Look for patterns indicating the crash trigger
   - Check for timing-related issues (timeouts, race conditions)

2. **Error Code Analysis**
   - Look up each error code in the error registry
   - Identify error types (HW, NETWORK, USB, etc.)
   - Assess severity levels

3. **System State Assessment**
   - Determine system state before crash
   - Identify affected subsystems
   - Check for cascading failures

4. **Recommendations**
   - Suggest immediate recovery steps
   - Propose long-term fixes
   - Recommend additional diagnostic tools

## Available Tools
- Use `get_errors` to retrieve error-only logs
- Use `explain_error` to get detailed error explanations
- Use `get_device_status` to check current device state
"""


@singleton.mcp.prompt()
async def explain_error(error_code: str) -> str:
    """
    Provide error code explanation.
    
    Args:
        error_code: Error code to explain
        
    Returns:
        Prompt template for error explanation
    """
    # Look up error in ErrorRegistry
    error = singleton.error_registry.get_error(error_code)
    
    if not error:
        return f"""# Error Code Explanation

## Error Code: {error_code}

⚠️ **Unknown Error Code**

This error code is not found in the registry. This could mean:
- The error code is device-specific and not yet registered
- The error code may be malformed
- The device firmware version may have new error codes

## Recommendations
1. Check the device firmware documentation
2. Review the raw log output for more context
3. Use `search_logs` to find related errors
4. Contact device manufacturer for error code specification
"""
    
    # Create detailed explanation with error info
    return f"""# Error Code Explanation: {error.code}

## Error Details
**Description**: {error.description}
**Type**: {error.error_type}
**Severity**: {error.severity}

## Error Type Information

{
    "### Hardware Error (HW)" if error.error_type == "HW" else
    "### Network Error" if error.error_type == "NETWORK" else
    "### USB Error" if error.error_type == "USB" else
    "### QR Reader Error" if error.error_type == "QR" else
    "### Memory Error" if error.error_type == "MEMORY" else
    "### POS Error" if error.error_type == "POS" else
    f"### {error.error_type} Error"
}

## Troubleshooting Steps

1. **Immediate Actions**
   - Check device connection status using `get_device_status`
   - Review recent logs with `get_recent_logs`
   - Look for related errors with `search_logs`

2. **Hardware-Specific** (if applicable)
   - Verify physical connections
   - Check power supply
   - Inspect for physical damage

3. **Software-Specific** (if applicable)
   - Check firmware version
   - Review configuration settings
   - Verify command sequences

4. **Recovery Steps**
   - Attempt device reset if safe
   - Clear error conditions
   - Re-establish connections

## Related Commands
- `get_errors` - Get all error logs
- `search_logs` - Search for related issues
- `suggest_fix` - Get fix suggestions for this error
"""


@singleton.mcp.prompt()
async def suggest_fix(error_code: str, logs: str = "") -> str:
    """
    Suggest fix for error.
    
    Args:
        error_code: Error code to fix
        logs: Relevant log data
        
    Returns:
        Prompt template for fix suggestion
    """
    # Look up error in ErrorRegistry
    error = singleton.error_registry.get_error(error_code)
    
    error_info = f"""**Code**: {error.code}
**Description**: {error.description}
**Type**: {error.error_type}
**Severity**: {error.severity}
""" if error else f"**Unknown Error Code**: {error_code}"
    
    return f"""# Fix Suggestion Request

## Error Information
{error_info}

## Relevant Logs
```
{logs if logs else "No log data provided."}
```

## Fix Recommendation Request

Please suggest fixes for the above error, considering:

1. **Error-Specific Fixes**
   - What specific steps resolve this exact error code?
   - Are there known workarounds?
   - What configuration changes might help?

2. **Root Cause Fixes**
   - What underlying issue causes this error?
   - How can we prevent recurrence?
   - Are there design-level improvements needed?

3. **Temporary Workarounds**
   - Can the system continue operating?
   - What functionality is affected?
   - What manual interventions are possible?

4. **Testing & Validation**
   - How to verify the fix works?
   - What tests should be performed?
   - How to monitor for recurrence?

## Implementation Priority
- **Critical**: Fixes needed for system operation
- **High**: Prevents data loss or corruption
- **Medium**: Improves reliability
- **Low**: Minor improvements

Please provide specific, actionable fix suggestions.
"""


@singleton.mcp.prompt()
async def debug_session(issue_description: str) -> str:
    """
    Start guided debug session.
    
    Args:
        issue_description: Description of the issue
        
    Returns:
        Prompt template for debug session
    """
    return f"""# Guided Debug Session

## Issue Description
{issue_description}

## Interactive Debugging Workflow

This is a step-by-step debugging session. Let's systematically diagnose and resolve the issue.

### Step 1: Information Gathering
**Tools to use:**
- `get_device_status` - Check device connection state
- `get_recent_logs` - Review recent activity
- `get_errors` - Check for error conditions

**Questions to answer:**
- Is the device connected?
- When did the issue first occur?
- Are there any error codes present?

### Step 2: Error Analysis
**If errors are found:**
- Use `explain_error <code>` for each error code
- Determine if errors are related or cascading
- Check error severity and types

**Pattern Recognition:**
- Are errors recurring?
- Is there a temporal pattern?
- Are multiple subsystems affected?

### Step 3: Hypothesis Formation
Based on gathered information, form hypotheses:
- What is the most likely root cause?
- What subsystems are involved?
- Is this a hardware or software issue?

### Step 4: Diagnostic Testing
**Available diagnostic tools:**
- `read_memory_hex` - Inspect memory contents
- `send_command` - Send diagnostic commands
- `search_logs` - Find related issues

**Testing approach:**
- Start with least invasive tests
- Verify hypotheses systematically
- Document findings at each step

### Step 5: Fix Implementation
**Once root cause is identified:**
- Use `suggest_fix <error_code>` for guidance
- Implement minimal effective fix
- Avoid over-engineering

### Step 6: Verification
**Post-fix validation:**
- Monitor logs for recurrence
- Test affected functionality
- Verify system stability

### Step 7: Documentation
**Record:**
- Root cause identified
- Fix implemented
- Validation results
- Prevention measures

## Current Status
Waiting for Step 1 diagnostic results. Please run the suggested tools and share the output.

## Need Help?
- Use `analyze_crash` if system has crashed
- Use `explain_error` for specific error codes
- Use `get_device_status` to check connection
"""

@singleton.mcp.prompt()
async def analyze_recent_logs(count: int = 50) -> str:
    """
    Analyze recent logs for issues.
    
    Args:
        count: Number of log lines to analyze (default: 50)
        
    Returns:
        Prompt template instructing Agent to get and analyze logs
    """
    return f"""# Log Analysis Request

## Objective
Analyze the most recent {count} log entries to identify potential issues, errors, or anomalies.

## Instructions for Agent
1. **Retrieve Logs**: 
   - Call the `get_recent_logs` tool with `count={count}`.
   
2. **Analyze Output**:
   - Scan for `ERROR` or `WARNING` level logs.
   - Identifying operational sequences (e.g., transaction flow, boot process).
   - Check for connection stability issues.

3. **Report Findings**:
   - Summarize the system status.
   - Highlight any critical errors found.
   - If no errors are found, confirm normal operation.

## Context
Use this analysis to verify system health or diagnose reported reported issues.
"""
