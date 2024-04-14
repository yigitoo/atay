import { useState, useRef, useEffect } from 'react'

import {
  BrowserRouter as Router,
  Routes,
  Route,
} from "react-router-dom";

import Home from './pages';
import Contact from './pages/contact';
import MapPage from './pages/map';
import AlertPage from './pages/alert';

export default function App() {

  return (
    <>
      <Router>
          <Routes>
              <Route exact path="/" element={<Home />} />
              <Route path="/index" element={<Home />} />
              <Route
                  path="/contact"
                  element={<Contact />}
              />
              <Route
                  path="/map"
                  element={<MapPage />}
              ></Route>
              <Route
                  path="/alert"
                  element={<AlertPage />}
              />
          </Routes>
      </Router>
    </>
  )
}
