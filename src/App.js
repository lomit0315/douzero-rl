import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { createTheme, ThemeProvider } from '@mui/material/styles';
import { ThemeProvider as StylesThemeProvider } from '@mui/styles';
import Navbar from './components/Navbar';
import LeaderBoard from './view/LeaderBoard';
import { PvEDoudizhuDemoView } from './view/PvEView';
import { DoudizhuReplayView, LeducHoldemReplayView } from './view/ReplayView';

const theme = createTheme();

const navbarSubtitleMap = {
    '/leaderboard': '',
    '/replay/doudizhu': 'Doudizhu',
    '/replay/leduc-holdem': "Leduc Hold'em",
    '/pve/doudizhu-demo': 'Doudizhu PvE Demo',
};

function App() {
    // todo: add 404 page
    return (
        <ThemeProvider theme={theme}>
            <StylesThemeProvider theme={theme}>
                <Router>
                    <Navbar subtitleMap={navbarSubtitleMap} />
                    <div style={{ marginTop: '75px' }}>
                        <Routes>
                            <Route path="/" element={<Navigate to="/leaderboard?type=game&name=leduc-holdem" replace />} />
                            <Route path="/leaderboard" element={<LeaderBoard />} />
                            <Route path="/replay/doudizhu" element={<DoudizhuReplayView />} />
                            <Route path="/replay/leduc-holdem" element={<LeducHoldemReplayView />} />
                            <Route path="/pve/doudizhu-demo" element={<PvEDoudizhuDemoView />} />
                        </Routes>
                    </div>
                </Router>
            </StylesThemeProvider>
        </ThemeProvider>
    );
}

export default App;
