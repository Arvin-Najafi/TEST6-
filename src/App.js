import React from 'react';
import { makeStyles } from '@mui/styles'; // MUI v5
import Header from './WebHeaderComponents/Header/Header';
import HeroArea from './WebHeaderComponents/HeroArea/HeroArea';
import FeatureArea from './WebHeaderComponents/FeatureArea/Feature';

const useStyles = makeStyles(() => ({
  root: {
    position: 'relative',
    minHeight: '100vh',
    overflowX: 'hidden',

  },
  video: {
    position: 'fixed',
    top: 0,
    left: 0,
    width: '100%',
    height: '100%',
    objectFit: 'cover',
    zIndex: -1,
  },
  content: {
    position: 'relative',
    zIndex: 1,
    color: '#fff',
    padding: '2rem',
  },
}));

export default function App() {
  const classes = useStyles();

  return (
    <div className={classes.root}>
      {/* Background Video */}
      <video autoPlay loop muted className={classes.video}>
        <source src={`${process.env.PUBLIC_URL}/background.mp4.mp4`} type="video/mp4" />
        Your browser does not support the video tag.
      </video>

      {/* Overlay Content */}
      <div className={classes.content}>
        <Header />
        <HeroArea />
      </div>
    </div>
  );
}
