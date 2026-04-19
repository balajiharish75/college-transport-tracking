import React from 'react';

const NetworkStatus = ({ status }) => {
  const getStatusColor = (status) => {
    switch (status) {
      case 'online': return 'green';
      case 'offline': return 'red';
      case 'error': return 'orange';
      default: return 'gray';
    }
  };

  const getStatusText = (status) => {
    switch (status) {
      case 'online': return 'Connected';
      case 'offline': return 'Disconnected';
      case 'error': return 'Connection Error';
      default: return 'Unknown';
    }
  };

  return (
    <div className="network-status">
      <span className="status-dot" style={{ 
        display: 'inline-block', 
        width: '12px', 
        height: '12px', 
        backgroundColor: getStatusColor(status), 
        borderRadius: '50%' 
      }} />
      <span className="status-text">{getStatusText(status)}</span>
    </div>
  );
};

export default NetworkStatus;