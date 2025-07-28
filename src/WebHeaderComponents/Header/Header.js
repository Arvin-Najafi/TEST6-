import React from 'react';
import './header.css';

function Header() {
  return (
    <header className="headerRoot">
      {/* Left: Logo */}
      <div className="headerLogo">
        <div className="logoMain">ADLERPORT</div>
        <div className="logoSub">GLOBAL LOGISTICS</div>
      </div>

      {/* Center: Language Switcher */}
      <div className="headerLang">
        <button className="langBtn active">🇺🇸 EN</button>
        <button className="langBtn">🇩🇪 DE</button>
      </div>

      {/* Right: Navigation */}
      <nav className="headerNav">
        <a href="#">Home</a>
        <a href="#">Services</a>
        <a href="#">About Us</a>
      </nav>
    </header>
  );
}

export default Header;
