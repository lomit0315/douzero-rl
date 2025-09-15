// import element ui
import 'element-theme-default';
import React from 'react';
import { createRoot } from 'react-dom/client';
import App from './App';
import './assets/index.scss';
import './i18n';

const container = document.getElementById('root');
const root = createRoot(container);
root.render(<App />);
