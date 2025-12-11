// Run this in mongosh: load('fix_action_log_details.js')
// This script stringifies all non-string details fields in action_logs
const logs = db.action_logs.find({ details: { $type: 'object' } });
logs.forEach(log => {
  db.action_logs.updateOne(
    { _id: log._id },
    { $set: { details: JSON.stringify(log.details) } }
  );
});
print('All non-string details fields have been stringified.');