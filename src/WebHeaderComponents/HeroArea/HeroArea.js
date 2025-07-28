import React from 'react';
import './heroarea.css';
import Feature from '../FeatureArea/Feature'; // This adds the button

function HeroArea() {
  return (
    <div className="heroTextContainer">
      <h1 className="heroLine">Adlerport</h1>
      <h1 className="heroLine">Global Logistics</h1>
      <h1 className="heroLine heroHighlight">Solutions</h1>

      {/* One button only */}
      <Feature />
    </div>
  );
}

export default HeroArea;
