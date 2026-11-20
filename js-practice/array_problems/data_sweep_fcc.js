function sanitizeLog(entry, disallowedCharacters) {
  const disallowedChars = new Set(disallowedCharacters);
  let output_str = "";
  for (const char of entry) {
    if(disallowedChars.has(char)) {
      output_str += "#";
    }else {
      output_str += char;
    }
  }
  return output_str;
}

console.log(sanitizeLog("DEBUG: Server started on port 3000",["a", "S", "r", "t"]));

function cleanLogs(logs, disallowedCharacters) {
  let informationEntryCount = 0;
  let sanitizedEntryCount = 0;
  for (const log of logs) {
    if(log.includes("$")) {
      return "Sanitizing stopped. Failure Reason: Fatal character occurred.";
    }else if(log.startsWith("/")) {
      informationEntryCount++;
    }else {
      sanitizeLog(log);
      sanitizedEntryCount++;
    }
  }
  return `Total Entry Count: ${logs.length}. Sanitized Entry Count: ${sanitizedEntryCount}. Informational Entry Count: ${informationEntryCount}. Finished sanitizing logs.`;
}

let logs_1 = [
  "INFO: Server started on port 3000",
  "DEBUG: user=admin token=abc123 connected",
  "WARN: High memory usage detected at 87%"
];

let logs_2 = [
  "FATAL: System overload detected, shutting down",
  "DEBUG: token=def456$ refreshed for session",
  "ERROR: Null pointer exception in module auth"
];

let logs_3 = [
  "ERROR: Failed to connect to db, retry=3",
  "DEBUG: api_key=XYZ789 used in request",
  "/INFO: Cache cleared successfully",
  "WARN: Disk usage at 92%, threshold=90%",
  "/INFO: Disk usage stabilized"
];

console.log(cleanLogs(logs_2, ["a", "A", "c", "T"]));
console.log(cleanLogs(logs_1, ["a", "A", "c", "T"]));
console.log(cleanLogs(logs_3, ["a", "A", "c", "T"]));
